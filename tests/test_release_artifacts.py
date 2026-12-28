from scripts.verify_release_artifacts import _unsafe_archive_member


def test_release_artifact_member_paths_reject_root_and_traversal_shapes():
    for member in (
        "/absolute.txt",
        "C:/absolute.txt",
        "pkg/../outside.txt",
        "pkg\\..\\outside.txt",
    ):
        assert _unsafe_archive_member(member)


def test_release_artifact_member_paths_allow_normal_package_members():
    for member in ("impactprism/__init__.py", "impactprism-0.4.8/PKG-INFO"):
        assert not _unsafe_archive_member(member)
