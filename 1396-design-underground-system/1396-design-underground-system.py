class UndergroundSystem:
    def __init__(self):
        self.check_ins = {}
        self.routes = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.check_ins.pop(id)
        route = (start_station, stationName)
        
        if route not in self.routes:
            self.routes[route] = [0, 0]
            
        self.routes[route][0] += t - start_time
        self.routes[route][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total_time, trip_count = self.routes[(startStation, endStation)]
        return total_time / trip_count
