import sys
import vtk

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtTest import QTest

from vtkmodules.qt.QVTKRenderWindowInteractor import (
    QVTKRenderWindowInteractor
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("VTK Viewport Operations Demo")
        self.resize(800, 600)

        self.vtk_widget = QVTKRenderWindowInteractor(self)
        self.setCentralWidget(self.vtk_widget)

        # Renderer
        self.renderer = vtk.vtkRenderer()
        self.vtk_widget.GetRenderWindow().AddRenderer(
            self.renderer
        )

        # Cube
        cube = vtk.vtkCubeSource()

        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(
            cube.GetOutputPort()
        )

        self.actor = vtk.vtkActor()
        self.actor.SetMapper(mapper)

        self.renderer.AddActor(self.actor)

        self.renderer.SetBackground(
            0.1,
            0.2,
            0.4
        )

        self.renderer.ResetCamera()

        self.vtk_widget.Initialize()
        self.vtk_widget.GetRenderWindow().Render()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    camera = window.renderer.GetActiveCamera()

    # Initial View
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

    QTest.qWait(2000)

    print("Move Cube")

    window.actor.SetPosition(0.5,0,0)
    window.renderer.ResetCamera()

    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(2000)

    print("Change Color")

    window.actor.GetProperty().SetColor(1, 0, 0)
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(4000)

    print("Opacity 50%")

    window.actor.GetProperty().SetOpacity(0.5)
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(2000)

    print("Hide Cube")

    window.actor.VisibilityOff()
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(2000)

    print("Show Cube")

    window.actor.VisibilityOn()
    window.vtk_widget.GetRenderWindow().Render()

    QTest.qWait(5000)

    sys.exit(app.exec())