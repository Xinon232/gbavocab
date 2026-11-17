"""Package a native standalone .dict builder with bundled Python/Tk."""
import argparse
import hashlib
import json
import os
import platform
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=ROOT / 'builder-dist')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    # uv standalone Python keeps Tcl/Tk 9 shared libraries outside the
    # dynamic loader's normal search path; include those actual dependencies.
    extra = []
    if sys.platform.startswith('linux'):
        for library in (Path(sys.base_prefix) / 'lib').glob('libtcl*.so'):
            extra.extend(['--add-binary', str(library) + os.pathsep + '.'])
    mac = sys.platform == 'darwin'
    if mac:
        extra.extend(['--osx-bundle-identifier', 'io.itch.halimj.gbavocab-builder'])
    subprocess.run([sys.executable, '-m', 'PyInstaller', *extra, '--noconfirm', '--clean', '--windowed', '--onedir', '--name', 'gbavocab-builder', '--distpath', str(args.output), '--workpath', str(args.output / 'work'), '--specpath', str(args.output), str(ROOT / 'builder/app.py')], check=True)
    if mac:
        # macOS: the app bundle with the license and instructions beside it.
        folder = args.output / 'gbavocab-builder-macos'
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir()
        app = folder / 'gbavocab-builder.app'
        shutil.move(str(args.output / 'gbavocab-builder.app'), str(app))
        exe = app / 'Contents/MacOS/gbavocab-builder'
    else:
        folder = args.output / 'gbavocab-builder'
        exe = folder / ('gbavocab-builder.exe' if sys.platform == 'win32' else 'gbavocab-builder')
    shutil.copy2(ROOT / 'LICENSE', folder / 'LICENSE.txt')
    shutil.copy2(ROOT / 'docs/full-controls.md', folder / 'INSTRUCTIONS.md')
    if not exe.is_file():
        raise RuntimeError('Packaged executable missing')
    if sys.platform == 'win32' and exe.read_bytes()[:2] != b'MZ':
        raise RuntimeError('Not a Windows PE executable')
    qa = args.output / 'verification'
    subprocess.run([str(exe), '--self-test', str(qa)], check=True, timeout=120)
    report = json.loads((qa / 'self-test.json').read_text())
    assert report['roundtrip'] and report['packaged'] and report['entries'] == 40010
    assert report['accent_indexes_verified'] and report['legacy_upgrade_verified']
    subprocess.run([str(exe), '--gui-smoke', str(qa)], check=True, timeout=60)
    smoke = json.loads((qa / 'gui-smoke.json').read_text())
    assert smoke['window_created'] and smoke['packaged'] and smoke['created_and_read_dict']
    for evidence in (report, smoke):
        assert evidence['zip_import'] and evidence['source_unchanged'] and evidence['both_indexes_verified']
        assert evidence['flagged_oversized'] == evidence['excluded'] == 4
        assert evidence['total'] - evidence['excluded'] - evidence.get('auto_excluded', 0) == evidence['entries']
    assert smoke['confirmation_exercised']
    assert smoke['accent_indexes_verified'] and smoke['legacy_upgrade_verified'] and smoke['gui_legacy_save_as_verified']
    if mac:
        # ditto keeps the bundle's symlinks, permissions and code signature.
        arch = 'apple-silicon' if platform.machine() == 'arm64' else 'intel'
        archive = str(args.output / f'gbavocab-builder-macos-{arch}.zip')
        subprocess.run(['ditto', '-c', '-k', '--sequesterRsrc', '--keepParent', str(folder), archive], check=True)
    else:
        archive = shutil.make_archive(str(args.output / ('gbavocab-builder-windows' if sys.platform == 'win32' else 'gbavocab-builder-linux')), 'zip', args.output, folder.name)
    manifest = dict(executable=str(exe.relative_to(args.output)), executable_sha256=hashlib.sha256(exe.read_bytes()).hexdigest(), archive=Path(archive).name, archive_sha256=hashlib.sha256(Path(archive).read_bytes()).hexdigest(), self_test=report, gui_smoke=smoke)
    (qa / 'package.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    print(json.dumps(manifest, indent=2))

if __name__ == '__main__':
    main()
