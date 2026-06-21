import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from PySide6.QtWidgets import QApplication

from vtk_demo import MainWindow


def get_window():

    app = QApplication.instance()

    if app is None:
        app = QApplication(sys.argv)

    return MainWindow()


# -----------------------------
# Widget Tests
# -----------------------------

def test_vtk_widget_exists():

    window = get_window()

    assert window.vtk_widget is not None


def test_renderer_exists():

    window = get_window()

    assert window.renderer is not None


def test_camera_exists():

    window = get_window()

    camera = window.renderer.GetActiveCamera()

    assert camera is not None


# -----------------------------
# Actor Tests
# -----------------------------

def test_actor_exists():

    window = get_window()

    assert window.actor is not None


def test_actor_move():

    window = get_window()

    window.actor.SetPosition(1, 0, 0)

    assert window.actor.GetPosition() == (
        1.0,
        0.0,
        0.0
    )


def test_actor_visibility():

    window = get_window()

    window.actor.VisibilityOff()

    assert window.actor.GetVisibility() == 0


def test_actor_color():

    window = get_window()

    window.actor.GetProperty().SetColor(
        1,
        0,
        0
    )

    assert (
        window.actor
        .GetProperty()
        .GetColor()
    ) == (
        1.0,
        0.0,
        0.0
    )


def test_actor_opacity():

    window = get_window()

    window.actor.GetProperty().SetOpacity(
        0.5
    )

    assert (
        window.actor
        .GetProperty()
        .GetOpacity()
    ) == 0.5


def test_actor_scale():

    window = get_window()

    window.actor.SetScale(
        2,
        2,
        2
    )

    assert window.actor.GetScale() == (
        2.0,
        2.0,
        2.0
    )


# -----------------------------
# Camera Tests
# -----------------------------

def test_camera_zoom():

    window = get_window()

    camera = window.renderer.GetActiveCamera()

    old_angle = camera.GetViewAngle()

    camera.Zoom(2)

    new_angle = camera.GetViewAngle()

    assert old_angle != new_angle


def test_camera_azimuth():

    window = get_window()

    camera = window.renderer.GetActiveCamera()

    old_position = camera.GetPosition()

    camera.Azimuth(45)

    new_position = camera.GetPosition()

    assert old_position != new_position


def test_camera_elevation():

    window = get_window()

    camera = window.renderer.GetActiveCamera()

    old_position = camera.GetPosition()

    camera.Elevation(20)

    new_position = camera.GetPosition()

    assert old_position != new_position


def test_camera_position():

    window = get_window()

    camera = window.renderer.GetActiveCamera()

    camera.SetPosition(
        10,
        20,
        30
    )

    assert camera.GetPosition() == (
        10.0,
        20.0,
        30.0
    )


def test_camera_focal_point():

    window = get_window()

    camera = window.renderer.GetActiveCamera()

    camera.SetFocalPoint(
        5,
        5,
        5
    )

    assert camera.GetFocalPoint() == (
        5.0,
        5.0,
        5.0
    )


# -----------------------------
# Renderer Tests
# -----------------------------

def test_renderer_has_actor():

    window = get_window()

    assert (
        window.renderer
        .VisibleActorCount()
        == 1
    )


def test_renderer_background():

    window = get_window()

    window.renderer.SetBackground(
        1,
        0,
        0
    )

    assert (
        window.renderer
        .GetBackground()
    ) == (
        1.0,
        0.0,
        0.0
    )