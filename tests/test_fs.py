from src.fs.vfs import VNode


def test_permisos_lectura_owner_vs_group():
    node = VNode(name="file.txt", owner="root", is_dir=False, mode="rwxr-x---")
    assert node.can_read("root") is True
    assert node.can_read("alice") is True


def test_acceso_denegado_y_permitido():
    node = VNode(name="file.txt", owner="root", is_dir=False, mode="rwx------")
    assert node.can_read("alice") is False
    node.mode = "rwxr-x---"
    assert node.can_read("alice") is True