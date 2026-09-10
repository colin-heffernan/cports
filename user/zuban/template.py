pkgname = "zuban"
pkgver = "0.11.2"
pkgrel = 0
build_style = "cargo"
make_dir = f"zuban-{pkgver}"
hostmakedepends = ["cargo-auditable", "git"]
makedepends = ["rust-std"]
pkgdesc = "Python Type Checker / Language Server"
license = "AGPL-3.0-only"
url = "https://zubanls.com"
_typeshed_commit = "85cb6b9e18516360d8a1acb2feaa34667b5cb4df"
_mypy_commit = "8236c93d899fa5225eb23644db802cf1e09196a7"
_django_stubs_commit = "285c72d3dd3bd2526a89a2668d4f3344e963985a"
source = [
    f"https://github.com/zubanls/zuban/archive/v{pkgver}.tar.gz",
    f"https://github.com/python/typeshed/archive/{_typeshed_commit}.tar.gz",
    f"https://github.com/davidhalter/mypy/archive/{_mypy_commit}.tar.gz",
    f"https://github.com/typeddjango/django-stubs/archive/{_django_stubs_commit}.tar.gz",
]
sha256 = [
    "6e4a95cdb22d1653cffc6f9ae38f287edfc190f2cc9a0f994539efb17b1b0ced",
    "07959670f0691d59aef08d43c7d7d524afae6c53a0aa6d5272f3937ecc0975d8",
    "b72ca9451aeced6cfa4897af69902b953e1c88503ad56b6cdeb382f831ee300f",
    "f2d7778e305e67b2457854bccdbe229b29e2c55e6fd40af28feafaa9174733c4",
]


def post_extract(self):
    self.rm(f"zuban-{pkgver}/third_party/typeshed", recursive=True)
    self.rm(
        f"zuban-{pkgver}/crates/zuban_python/tests/mypylike/mypy",
        recursive=True,
    )
    self.rm(f"zuban-{pkgver}/third_party/django-stubs", recursive=True)
    self.mv(
        f"typeshed-{_typeshed_commit}",
        f"zuban-{pkgver}/third_party/typeshed",
    )
    self.mv(
        f"mypy-{_mypy_commit}",
        f"zuban-{pkgver}/crates/zuban_python/tests/mypylike/mypy",
    )
    self.mv(
        f"django-stubs-{_django_stubs_commit}",
        f"zuban-{pkgver}/third_party/django-stubs",
    )


def pre_build(self):
    # This can probably be done better.
    self.cp(f"zuban-{pkgver}/vendor", "vendor", recursive=True)


def post_install(self):
    self.install_license("LICENSE")
