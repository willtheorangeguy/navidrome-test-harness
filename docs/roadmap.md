# Scope and limitations

## Compatibility

The pinned server identifies itself as Navidrome 0.65.0 (b2debbb3). The reference interface is `Go 1.25, Navidrome Go PDK b2debbb31c4c75cfede0c9f757c1abd03de476d4, Extism v1.1.3`. The registry advertises Linux targets `amd64 arm64 386 arm/v6 arm/v7 riscv64`. The recorded run used x86_64 and the release workflow builds for Linux amd64. Other targets have no recorded validation here.

## Project isolation

Interactive source checkouts of this repository share the default Compose project on the same Docker engine. Their local credentials can differ. Running reset from one checkout can remove the other's volumes. Use automatic test names for parallel tests and [explicit release project names](deployment.md) for side-by-side inspection.

## Coverage boundary

The example exercises the scrobbler capability. Plugins requiring library write access or other permissions need their own grant and checks. Review [configuration](configuration.md) before testing another release.
