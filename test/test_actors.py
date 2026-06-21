import vtk

def test_actor_visibility_toggle():

    actor = vtk.vtkActor()

    assert actor.GetVisibility() == 1

    actor.VisibilityOff()
    assert actor.GetVisibility() == 0

    actor.VisibilityOn()
    assert actor.GetVisibility() == 1


def test_actor_move_multiple_positions():

    actor = vtk.vtkActor()

    actor.SetPosition(10, 20, 30)

    assert actor.GetPosition() == (10.0, 20.0, 30.0)

    actor.SetPosition(-5, 15, 0)

    assert actor.GetPosition() == (-5.0, 15.0, 0.0)

def test_actor_scale():

    actor = vtk.vtkActor()

    actor.SetScale(2, 2, 2)

    assert actor.GetScale() == (2.0, 2.0, 2.0)


def test_actor_scale():     #actor resized

    actor = vtk.vtkActor()

    actor.SetScale(2, 2, 2)

    assert actor.GetScale() == (2.0, 2.0, 2.0)



def test_multiple_actors():       #manages multiple actors

    actor1 = vtk.vtkActor()
    actor2 = vtk.vtkActor()

    renderer = vtk.vtkRenderer()

    renderer.AddActor(actor1)
    renderer.AddActor(actor2)

    assert renderer.VisibleActorCount() == 2


def test_renderer_actor_count():        #scene validation

    actor = vtk.vtkActor()

    renderer = vtk.vtkRenderer()

    renderer.AddActor(actor)

    assert renderer.VisibleActorCount() == 1