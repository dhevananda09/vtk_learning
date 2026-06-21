import sys
from pathlib import Path

sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)

from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest

from vtk_pyside import MainWindow


def test_vtk_widget_exists():

    app = QApplication.instance()

    if app is None:
        app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    QTest.qWait(1000)

    assert window.vtk_widget is not None   #VTK Widget created successfully


def test_renderer_has_actor():

    app = QApplication.instance()

    if app is None:
        app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    QTest.qWait(1000)

    assert window.renderer.VisibleActorCount() == 1    #Renderer contains the cube actor


def test_camera_exists():   

    app = QApplication.instance()

    if app is None:
        app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    QTest.qWait(1000)

    camera = window.renderer.GetActiveCamera()

    assert camera is not None    #Renderer has an active camera

def test_viewport_operations_demo():

    app = QApplication.instance()

    if app is None:
        app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    camera = window.renderer.GetActiveCamera()

    # Keep window visible
    QTest.qWait(2000)

    print("Rotate")

    camera.Azimuth(90)
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(2000)

    print("Elevation")

    camera.Elevation(45)
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(2000)

    print("Zoom")

    camera.Zoom(3)
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(5000)

    assert camera is not None