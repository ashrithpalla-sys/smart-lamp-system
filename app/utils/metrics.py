import time
from collections import defaultdict



class Metrics:


    def __init__(self):

        self.data=defaultdict(list)



    def measure(
        self,
        name
    ):

        return time.perf_counter()



    def record(
        self,
        name,
        start
    ):

        self.data[name].append(

            time.perf_counter()-start

        )



    def report(self):

        for name,values in self.data.items():

            avg=sum(values)/len(values)

            print(
                name,
                avg*1000,
                "ms"
            )



metrics=Metrics()