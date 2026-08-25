from calculations.kinetics import solve_reactor_kinetics

def test_reactor_solver():
    t, solution = solve_reactor_kinetics(k=0.1, time_max=10.0)

    assert len(t) == 100, "Error: Incorrect time interval length!"

    print("Reactor kinetics test passed successfully!")

test_reactor_solver()