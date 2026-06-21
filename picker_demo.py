import vtk

# Cube Source
cube = vtk.vtkCubeSource()

# Mapper
mapper = vtk.vtkPolyDataMapper()
mapper.SetInputConnection(cube.GetOutputPort())

# Actor
actor = vtk.vtkActor()
actor.SetMapper(mapper)

# Renderer
renderer = vtk.vtkRenderer()
renderer.AddActor(actor)

# Render Window
render_window = vtk.vtkRenderWindow()
render_window.AddRenderer(renderer)
render_window.SetSize(300, 300)

# Render scene
render_window.Render()

# Picker
picker = vtk.vtkPropPicker()

# Try to pick near center of viewport
picker.Pick(150, 150, 0, renderer)

selected_actor = picker.GetActor()

if selected_actor:
    print("Actor Selected")
else:
    print("No Actor Selected")


interactor = vtk.vtkRenderWindowInteractor()

interactor.SetRenderWindow(render_window)

interactor.Initialize()

interactor.Start()