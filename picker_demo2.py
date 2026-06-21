import vtk

def on_left_click(obj, event):

    # Get mouse click coordinates
    x, y = obj.GetEventPosition()

    print(f"\nClicked At: ({x}, {y})")

    picker = vtk.vtkPropPicker()

    picker.Pick(
        x,
        y,
        0,
        renderer
    )

    selected_actor = picker.GetActor()

    if selected_actor == cube_actor:

        print("Cube Selected")

        cube_actor.GetProperty().SetColor(
            1, 0, 0
        )

    elif selected_actor == sphere_actor:

        print("Sphere Selected")

        sphere_actor.GetProperty().SetColor(
            0, 1, 0
        )

    else:

        print("Nothing Selected")

    render_window.Render()


cube = vtk.vtkCubeSource()

cube_mapper = vtk.vtkPolyDataMapper()

cube_mapper.SetInputConnection(
    cube.GetOutputPort()
)

cube_actor = vtk.vtkActor()

cube_actor.SetMapper(
    cube_mapper
)

cube_actor.SetPosition(
    -2,
    0,
    0
)

sphere = vtk.vtkSphereSource()

sphere_mapper = vtk.vtkPolyDataMapper()

sphere_mapper.SetInputConnection(
    sphere.GetOutputPort()
)

sphere_actor = vtk.vtkActor()

sphere_actor.SetMapper(
    sphere_mapper
)

sphere_actor.SetPosition(
    2,
    0,
    0
)

renderer = vtk.vtkRenderer()

renderer.AddActor(
    cube_actor
)

renderer.AddActor(
    sphere_actor
)

renderer.SetBackground(
    0.1,
    0.2,
    0.4
)


render_window = vtk.vtkRenderWindow()

render_window.AddRenderer(
    renderer
)

render_window.SetSize(
    800,
    600
)

renderer.ResetCamera()

render_window.Render()


interactor = vtk.vtkRenderWindowInteractor()

interactor.SetRenderWindow(
    render_window
)

interactor.AddObserver(
    "LeftButtonPressEvent",
    on_left_click
)


render_window.Render()

interactor.SetInteractorStyle(None)#for scn to stay fixed

interactor.Initialize()

interactor.Start()