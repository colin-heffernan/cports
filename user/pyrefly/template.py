pkgname = "pyrefly"
pkgver = "1.5.3"
pkgrel = 0
build_style = "cargo"
make_check_args = ["--", "--skip", "test_get_source_db_always_configures_paths"]
hostmakedepends = ["cargo-auditable"]
makedepends = ["pkgconf", "rust-std", "zstd-devel"]
checkdepends = ["bash"]
pkgdesc = "Fast type checker and language server for Python"
license = "MIT"
url = "https://pyrefly.org"
source = f"https://github.com/pyrefly-org/pyrefly/archive/{pkgver}.tar.gz"
sha256 = "57687cdca896e12a40bf0044c44b60f7d0b6459f65bb6b979dca7dc41674b2e8"


def post_install(self):
    self.install_license("LICENSE")
