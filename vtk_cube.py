import vtk

# Create Cube
cube = vtk.vtkCubeSource()

# Convert cube data for rendering to something the graphics card can draw
mapper = vtk.vtkPolyDataMapper()
mapper.SetInputConnection(cube.GetOutputPort()) #connect cube to mapper

# Create Actor actors ate object visible on the screen
actor = vtk.vtkActor()
actor.SetMapper(mapper) #connect actor with mapper

# Create Renderer (like a stage)
renderer = vtk.vtkRenderer()
renderer.AddActor(actor)#add cube inside renderer

camera = renderer.GetActiveCamera()
camera.Azimuth(30)  #rotates the camera left/right
camera.Elevation(20)  #move up and down

renderer.SetBackground(0.1, 0.2, 0.4)

# Create Render Window
render_window = vtk.vtkRenderWindow()
render_window.AddRenderer(renderer) #put rendered inside window
render_window.SetSize(800, 600)

# Create Interactor interactor = mouse and keyboard control 
interactor = vtk.vtkRenderWindowInteractor()
interactor.SetRenderWindow(render_window)#connect interactor to window

# Display
render_window.Render()
interactor.Start()