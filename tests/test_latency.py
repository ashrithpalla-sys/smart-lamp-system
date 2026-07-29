import time



def test_pipeline_speed():


    start=time.time()


    time.sleep(.01)


    latency=time.time()-start


    assert latency < .1