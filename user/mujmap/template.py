pkgname = "mujmap"
pkgver = "0.2.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "Bridge for synchronizing email and tags between JMAP and notmuch"
license = "GPL-3.0-only"
url = "https://github.com/elizagamedev/mujmap"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "924af257abe49596d80d97079bfb1ab37bd31f5b903310b836eeeeb9c7b74c23"


def post_install(self):
    self.install_license("LICENSE")
