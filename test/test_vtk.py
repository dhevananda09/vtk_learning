import vtk


def test_actor_visibility():

    actor = vtk.vtkActor()

    actor.VisibilityOff()   #see if actor is hidden or not visible
    assert actor.GetVisibility() == 0   

    actor.VisibilityOn()    #see if actor is visible
    assert actor.GetVisibility() == 1


def test_actor_position():

    actor = vtk.vtkActor()

    actor.SetPosition(10, 20, 30)

    assert actor.GetPosition() == (10.0, 20.0, 30.0) #checking if the actor moved to a new loc


def test_actor_rotation():

    actor = vtk.vtkActor()

    actor.RotateX(45)

    orientation = actor.GetOrientation()

    assert round(orientation[0], 2) == 45.00     #see if object is rotated


def test_camera_azimuth():

    renderer = vtk.vtkRenderer()

    camera = renderer.GetActiveCamera()

    old_position = camera.GetPosition()

    camera.Azimuth(30)   #see if camera is rotated horizonticaly

    new_position = camera.GetPosition()

    assert old_position != new_position


def test_camera_elevation():

    renderer = vtk.vtkRenderer()

    camera = renderer.GetActiveCamera()

    old_position = camera.GetPosition()

    camera.Elevation(20)  #see if camera is rotated vertically

    new_position = camera.GetPosition()

    assert old_position != new_position


def test_camera_reset():   #first create an actor and test whether camera can be reset

    cube = vtk.vtkCubeSource()

    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(cube.GetOutputPort())

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)

    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)

    camera = renderer.GetActiveCamera()

    camera.SetPosition(100, 100, 100)

    old_position = camera.GetPosition()

    renderer.ResetCamera()

    new_position = camera.GetPosition()

    assert old_position != new_position