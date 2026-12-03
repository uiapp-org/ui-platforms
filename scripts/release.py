#!/usr/bin/env python3
"""Выпуски UI на GitHub: подготовка и публикация.

Этот репозиторий — только для выпусков (как у INCY): README со ссылками на скачивание, RELEASE.json — лента
обновлений для приложений, obtainium.json — настройки Obtainium. Исходного кода здесь нет; сборки берутся из
apps/dist основного проекта.

Команды (без --publish ничего в интернет не уходит — только подготовка в out/ и проверка):

    scripts/release.py init     --repo НИК/ИМЯ [--publish]           подставить адрес репозитория, создать его на GitHub
    scripts/release.py android  --version 1.3.3 --build 8 [--publish] выпуск для Android и Android TV
    scripts/release.py desktop  --version 1.3.3 --build 8 [--publish] выпуск для Windows и Linux

Публикует от имени того, кто сейчас вошёл в `gh` (переключить: `gh auth switch`).

Правила, которые скрипт держит сам:
- APK, подписанный отладочным ключом, не выпускается: следующая версия с настоящим ключом не встала бы поверх.
  У всех выпусков Android один постоянный ключ.
- Версия и сборка не откатываются назад, уже существующий выпуск не перезаписывается.
- Обновление одной системы не трогает запись другой в RELEASE.json.
- Постоянный выпуск `latest` — копия текущих файлов, ссылки README ведут на него и не меняются от версии к версии.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent          # publish/github
PROJECT = HERE.parent.parent                            # корень основного проекта
DIST = PROJECT / 'apps' / 'dist'
TOOLCHAIN = PROJECT / 'apps' / '.toolchain'
OUT = HERE / 'out'
MANIFEST = HERE / 'RELEASE.json'
PACKAGE = 'org.uiapp.ui'
PLACEHOLDER = 'OWNER/REPO'
# Тексты на GitHub — по-английски, как у INCY; русская документация — README.ru.md.
DESCRIPTION = ('UI — a one-button client for Xray subscriptions. Downloads for Android, Android TV, Windows and Linux; '
               'iPhone and Mac coming soon. Builds and release info only, no source code.')
LATEST_NOTES = 'Permanent links to the current files for every platform. Version numbers are in the separate releases.'

# Имена файлов в выпуске — постоянные: по ним работают ссылки README, Obtainium и обновление внутри приложения.
ANDROID_FILES = {
    'UI.apk': 'UI-{v}-android-universal.apk',
    'UI-arm64-v8a.apk': 'UI-{v}-android-arm64-v8a.apk',
    'UI-armeabi-v7a.apk': 'UI-{v}-android-armeabi-v7a.apk',
    'UI-x86_64.apk': 'UI-{v}-android-x86_64.apk',
}
DESKTOP_FILES = {
    'UI-windows-x64.zip': 'UI-{v}-windows-amd64.zip',
    'UI-windows-arm64.zip': 'UI-{v}-windows-arm64.zip',
    'UI-linux-x64.tar.gz': 'UI-{v}-linux-amd64.tar.gz',
    'UI-linux-arm64.tar.gz': 'UI-{v}-linux-arm64.tar.gz',
}


def fail(message):
    print('Ошибка: ' + message, file=sys.stderr)
    sys.exit(1)


def run(*args, cwd=HERE, capture=False, env=None):
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=capture, env=env)
    if result.returncode != 0:
        fail(f'{" ".join(args)}\n{result.stderr if capture else ""}')
    return result.stdout if capture else ''


def sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def version_key(text):
    return tuple(int(x) for x in text.split('.'))


def load_manifest():
    return json.loads(MANIFEST.read_text(encoding='utf-8'))


def save_manifest(data):
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def repo_of(args):
    """Адрес репозитория: из --repo или из README, куда его вписал init."""
    if args.repo:
        return args.repo
    text = (HERE / 'README.md').read_text(encoding='utf-8')
    if PLACEHOLDER in text:
        fail('адрес репозитория ещё не задан: сначала scripts/release.py init --repo НИК/ИМЯ')
    found = re.search(r'github\.com/([\w.-]+/[\w.-]+)/releases', text)
    if not found:
        fail('не нашёл адрес репозитория в README.md')
    return found.group(1)


def check_not_rollback(entry, version, build, platform):
    if not entry:
        return
    if version_key(version) < version_key(entry['version']) or build < entry.get('build', 0):
        fail(f'{platform}: {version} ({build}) старше уже выпущенной {entry["version"]} ({entry.get("build")}) — назад не выпускаем')
    if version == entry['version'] and build == entry.get('build'):
        fail(f'{platform}: версия {version} ({build}) уже выпущена')


def stage(files, version, tag):
    """Копирует сборки в out/<tag>/ под постоянными именами и пишет SHA256SUMS."""
    folder = OUT / tag
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    sums = {}
    for name, source in files.items():
        path = DIST / source.format(v=version)
        if not path.exists():
            fail(f'нет сборки {path} — сначала соберите версию {version}')
        shutil.copy2(path, folder / name)
        sums[name] = sha256(folder / name)
    (folder / 'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n, h in sums.items()), encoding='utf-8')
    return folder, sums


def check_apk(path, version, build):
    """Пакет, версия, отсутствие отладочного флага и — главное — подпись не отладочным ключом."""
    tools = sorted((TOOLCHAIN / 'android-sdk' / 'build-tools').glob('*'))
    if not tools:
        fail('нет Android build-tools в apps/.toolchain')
    aapt, apksigner = tools[-1] / 'aapt', tools[-1] / 'apksigner'
    badging = run(str(aapt), 'dump', 'badging', str(path), capture=True)
    head = re.search(r"package: name='([^']+)' versionCode='(\d+)' versionName='([^']+)'", badging)
    if not head:
        fail(f'{path.name}: не удалось прочитать сведения о пакете')
    name, code, name_version = head.group(1), int(head.group(2)), head.group(3)
    if name != PACKAGE:
        fail(f'{path.name}: пакет {name}, а нужен {PACKAGE}')
    if name_version != version or code != build:
        fail(f'{path.name}: внутри версия {name_version} ({code}), а выпускается {version} ({build})')
    if "application-debuggable" in badging:
        fail(f'{path.name}: отладочная сборка (debuggable) — в выпуск нельзя')
    env = dict(os.environ, JAVA_HOME=str(TOOLCHAIN / 'jdk'))
    certs = run(str(apksigner), 'verify', '--print-certs', str(path), capture=True, env=env)
    if 'CN=Android Debug' in certs:
        fail(f'{path.name}: подписан отладочным ключом. Нужен постоянный ключ выпуска — см. publish/RELEASING.md, «Ключ подписи Android»')
    return certs


def gh_release_exists(repo, tag):
    result = subprocess.run(['gh', 'release', 'view', tag, '--repo', repo], cwd=HERE, capture_output=True, text=True)
    return result.returncode == 0


def publish(repo, tag, title, notes, folder, files):
    if gh_release_exists(repo, tag):
        fail(f'выпуск {tag} уже есть на GitHub — не перезаписываю')
    assets = [str(folder / n) for n in files] + [str(folder / 'SHA256SUMS')]
    run('gh', 'release', 'create', tag, '--repo', repo, '--title', title, '--notes', notes, *assets)
    # Постоянный выпуск latest: те же файлы, ссылки README не меняются от версии к версии.
    if not gh_release_exists(repo, 'latest'):
        run('gh', 'release', 'create', 'latest', '--repo', repo, '--title', 'Latest files',
            '--notes', LATEST_NOTES, '--latest=false')
    combined = OUT / 'latest-SHA256SUMS'
    previous = subprocess.run(['gh', 'release', 'download', 'latest', '--repo', repo, '--pattern', 'SHA256SUMS', '--output', str(combined), '--clobber'],
                              cwd=HERE, capture_output=True, text=True)
    lines = {}
    if previous.returncode == 0 and combined.exists():
        for line in combined.read_text(encoding='utf-8').splitlines():
            if '  ' in line:
                h, n = line.split('  ', 1)
                lines[n] = h
    for line in (folder / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        h, n = line.split('  ', 1)
        lines[n] = h
    (folder / 'latest' ).mkdir(exist_ok=True)
    merged = folder / 'latest' / 'SHA256SUMS'
    merged.write_text(''.join(f'{h}  {n}\n' for n, h in sorted(lines.items())), encoding='utf-8')
    run('gh', 'release', 'upload', 'latest', '--repo', repo, '--clobber', *[str(folder / n) for n in files], str(merged))


def commit_manifest(message):
    if not (HERE / '.git').exists():
        fail('здесь ещё нет git-репозитория — сначала scripts/release.py init --repo НИК/ИМЯ --publish')
    run('git', 'add', 'RELEASE.json', 'README.md', 'README.ru.md', 'obtainium.json', 'scripts')
    # UI_COMMIT_TRAILER — необязательная последняя строка сообщения коммита (например, соавтор).
    trailer = os.environ.get('UI_COMMIT_TRAILER', '').strip()
    run('git', 'commit', '-m', message + (f'\n\n{trailer}' if trailer else ''))
    run('git', 'push')


def cmd_init(args):
    if not re.fullmatch(r'[\w.-]+/[\w.-]+', args.repo or ''):
        fail('укажите --repo в виде НИК/ИМЯ')
    owner = args.repo.split('/')[0]
    for name in ['README.md', 'README.ru.md', 'obtainium.json']:
        path = HERE / name
        text = path.read_text(encoding='utf-8')
        text = text.replace(PLACEHOLDER, args.repo).replace('"author": "OWNER"', f'"author": "{owner}"')
        path.write_text(text, encoding='utf-8')
    print(f'Адрес {args.repo} подставлен в README.md, README.ru.md и obtainium.json.')
    if not args.publish:
        print('Репозиторий на GitHub не создан: добавьте --publish, когда будете готовы.')
        return
    if not (HERE / '.git').exists():
        run('git', 'init', '-b', 'main')
    run('git', 'add', '-A')
    run('git', 'commit', '-m', 'Выпуски UI')
    run('gh', 'repo', 'create', args.repo, '--public', '--source', '.', '--push', '--homepage', 'https://uiapp.org',
        '--disable-issues', '--disable-wiki',
        '--description', DESCRIPTION)
    print(f'Готово: https://github.com/{args.repo}')


def cmd_platform(args, platform):
    files = ANDROID_FILES if platform == 'android' else DESKTOP_FILES
    manifest = load_manifest()
    check_not_rollback(manifest.get(platform), args.version, args.build, platform)
    tag = f'{platform}-v{args.version}'
    folder, sums = stage(files, args.version, tag)
    if platform == 'android':
        for name in files:
            check_apk(folder / name, args.version, args.build)
    repo = repo_of(args) if args.publish else (args.repo or PLACEHOLDER)
    base = f'https://github.com/{repo}/releases/download/{tag}'
    entry = {'version': args.version, 'build': args.build}
    if platform == 'android':
        entry.update(name=f'UI Android {args.version}', download=f'{base}/UI.apk', sha256=sums['UI.apk'],
                     files={n: {'url': f'{base}/{n}', 'sha256': sums[n]} for n in files})
        title = f'Android v{args.version}'
        notes = (f'UI for Android and Android TV {args.version}.\n\n`UI.apk` works on every device; `UI-armeabi-v7a.apk` is for TVs '
                 'and older set-top boxes. Checksums are in `SHA256SUMS`.')
    else:
        pick = lambda n: {'url': f'{base}/{n}', 'sha256': sums[n]}
        entry.update(name=f'UI Desktop {args.version}',
                     windows={'x64': pick('UI-windows-x64.zip'), 'arm64': pick('UI-windows-arm64.zip')},
                     linux={'x64': pick('UI-linux-x64.tar.gz'), 'arm64': pick('UI-linux-arm64.tar.gz')})
        title = f'Desktop v{args.version}'
        notes = f'UI for Windows and Linux {args.version}. Checksums are in `SHA256SUMS`.'
    if args.note:
        notes = args.note.strip() + '\n\n' + notes
    print(f'Подготовлено в {folder}:')
    for name, digest in sums.items():
        print(f'  {name}  {digest}')
    if not args.publish:
        print('Ничего не опубликовано (нет --publish). RELEASE.json не изменён.')
        return
    publish(repo, tag, title, notes, folder, list(files))
    manifest[platform] = entry
    save_manifest(manifest)
    commit_manifest(f'{title}: ссылки и контрольные суммы')
    print(f'Опубликовано: https://github.com/{repo}/releases/tag/{tag}')


def main():
    parser = argparse.ArgumentParser(description='Выпуски UI на GitHub')
    parser.add_argument('command', choices=['init', 'android', 'desktop'])
    parser.add_argument('--repo', help='НИК/ИМЯ репозитория на GitHub')
    parser.add_argument('--version', help='версия, например 1.3.3')
    parser.add_argument('--build', type=int, help='номер сборки (versionCode у Android)')
    parser.add_argument('--note', help='абзац в начале описания выпуска (по-английски), например о смене пакета')
    parser.add_argument('--publish', action='store_true', help='действительно опубликовать на GitHub')
    args = parser.parse_args()
    if args.command == 'init':
        cmd_init(args)
        return
    if not args.version or not args.build:
        fail('нужны --version и --build')
    cmd_platform(args, args.command)


if __name__ == '__main__':
    main()
