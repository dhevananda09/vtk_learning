import sys
import vtk

from PySide6.QtWidgets import QApplication, QMainWindow

from vtkmodules.qt.QVTKRenderWindowInteractor import (
    QVTKRenderWindowInteractor
)

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("VTK + PySide6")
        self.resize(800, 600)

        # Create VTK Widget
        self.vtk_widget = QVTKRenderWindowInteractor(self)
        self.setCentralWidget(self.vtk_widget)

        # Create Renderer
        self.renderer = vtk.vtkRenderer()
        self.vtk_widget.GetRenderWindow().AddRenderer(self.renderer)

        # Create Cube
        cube = vtk.vtkCubeSource()

        # Create Mapper
        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(cube.GetOutputPort())

        # Create Actor
        actor = vtk.vtkActor()
        actor.SetMapper(mapper)

        # Add Actor to Renderer
        self.renderer.AddActor(actor)

        # Background Color
        self.renderer.SetBackground(0.1, 0.2, 0.4)

        # Camera
        camera = self.renderer.GetActiveCamera()
        camera.Azimuth(30)
        camera.Elevation(20)

        # Fit camera to actor
        self.renderer.ResetCamera()

        # Initialize VTK
        self.vtk_widget.Initialize()

        # Render Scene
        self.vtk_widget.GetRenderWindow().Render()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())