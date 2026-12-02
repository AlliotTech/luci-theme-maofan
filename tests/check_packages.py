from pathlib import Path
import tarfile
import json

root = Path(__file__).resolve().parents[1]
for pkg in sorted((root / 'dist').glob('*.ipk')):
	with tarfile.open(pkg) as t:
		with tarfile.open(fileobj=t.extractfile('./data.tar.gz')) as d:
			members = {str(Path(m.name)): m for m in d.getmembers()}
			for name, m in members.items():
				assert '..' not in Path(name).parts and not Path(name).is_absolute()
				if not m.isfile():
					continue
				assert all(str(parent) in members for parent in Path(name).parents if str(parent) != '.'), (pkg, name)
				if name.endswith('.json'):
					json.loads(d.extractfile(m).read())
				if (
					'libexec/rpcd/' in name
					or name.endswith('maofan-run')
					or '/uci-defaults/' in name
					or 'etc/init.d/' in name
				):
					assert m.mode == 0o755, (name, oct(m.mode))
	print('OK', pkg.name)
