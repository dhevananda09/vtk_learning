import vtk

def test_camera_zoom():

    renderer = vtk.vtkRenderer()

    camera = renderer.GetActiveCamera()

    old_angle = camera.GetViewAngle()

    camera.Zoom(2.0)

    new_angle = camera.GetViewAngle()

    assert old_angle != new_angle


def test_camera_pan():    #entire scene shift left/right

    renderer = vtk.vtkRenderer()

    camera = renderer.GetActiveCamera()

    old_position = camera.GetPosition()

    camera.SetPosition(
        old_position[0] + 10,
        old_position[1],
        old_position[2]
    )

    new_position = camera.GetPosition()

    assert old_position != new_position

def test_actor_visibility_off():  #actr disappears

    actor = vtk.vtkActor()

    actor.VisibilityOff()

    assert actor.GetVisibility() == 0


def test_actor_visibility_on():   #actor appears

    actor = vtk.vtkActor()

    actor.VisibilityOn()

    assert actor.GetVisibility() == 1


def test_actor_move():

    actor = vtk.vtkActor()

    actor.SetPosition(25, 15, 5)

    assert actor.GetPosition() == (25.0, 15.0, 5.0)


def test_camera_focal_point():  #The camera focal point represents the location in the scene that the camera is currently directed toward

    renderer = vtk.vtkRenderer()

    camera = renderer.GetActiveCamera()

    camera.SetFocalPoint(5, 5, 5)

    assert camera.GetFocalPoint() == (5.0, 5.0, 5.0)
