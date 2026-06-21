import vtk

cube = vtk.vtkCubeSource()

cube_mapper = vtk.vtkPolyDataMapper()
cube_mapper.SetInputConnection(
    cube.GetOutputPort()
)

cube_actor = vtk.vtkActor()
cube_actor.SetMapper(cube_mapper)

cube_actor.SetPosition(-2, 0, 0)

sphere = vtk.vtkSphereSource()

sphere_mapper = vtk.vtkPolyDataMapper()
sphere_mapper.SetInputConnection(
    sphere.GetOutputPort()
)

sphere_actor = vtk.vtkActor()
sphere_actor.SetMapper(sphere_mapper)

sphere_actor.SetPosition(2, 0, 0)

renderer = vtk.vtkRenderer()

renderer.AddActor(cube_actor)
renderer.AddActor(sphere_actor)

render_window = vtk.vtkRenderWindow()

render_window.AddRenderer(renderer)

render_window.SetSize(800, 600)

renderer.ResetCamera()

render_window.Render()

picker = vtk.vtkPropPicker()

# Pick near left side
picker.Pick(
    616,
    300,
    0,
    renderer
)

selected_actor = picker.GetActor()

if selected_actor == cube_actor:

    print("Cube Selected")

elif selected_actor == sphere_actor:

    print("Sphere Selected")

else:

    print("Nothing Selected")


render_window.Render()

interactor = vtk.vtkRenderWindowInteractor()

interactor.SetRenderWindow(
    render_window
)
interactor.SetInteractorStyle(None)#for scn to stay fixed

interactor.Initialize()

interactor.Start()