"""
    simulated computers used by the tests of the SystemMonitor: the usage of the real computer changes all the time
"""

"""extra import"""
import os
from types import SimpleNamespace
from unittest import mock

"""core imports"""
from classes.monitors.systemMonitor import *
from classes.systems.system import System
from classes.systems.systemComponents.processors.processor import Processor
from classes.systems.systemComponents.systemStockages.ram import Ram
from classes.systems.systemComponents.systemStockages.systemStockage import SystemStockage

def get_test_path(path: str):
    """
        function used for get the path of a simulated stockage as the computer writes it: "/usb" on Linux and macOS, "C:\\usb" on Windows
    """
    return os.path.abspath(path)

class SimulatedComputer:
    """
        computer whose values are chosen by the test, read by the SystemMonitor in place of the real one

            attributes:
                processorUsage, temperature, ramUsage: values given to the monitor
                stockages: {path of the stockage: usage}
                readOnlyPaths: paths of the stockages in read only
                clock: moment given by time.monotonic, in seconds
    """

    def __init__(self):
        self.processorUsage = 10.0
        self.temperature = 40.0
        self.ramUsage = 30.0
        self.stockages = {get_test_path("/"): 50.0}
        self.readOnlyPaths = []
        self.clock = 1000.0

    def build_system(self, **attributes):
        """
            method used in place of the creation of a MainSystem
        """
        return System(systemName="simulated", systemComponents={
            "processor": Processor(processorUsagePercentage=self.processorUsage),
            "ram": Ram(stockageUsagePercentage=self.ramUsage),
            "stockages": [SystemStockage(folderPath=path, stockageUsagePercentage=usage) for path, usage in self.stockages.items()]
        }, **attributes)

    def install(self, test):
        """
            method used for give this computer to the monitors until the end of the test
        """
        for patch in [
            mock.patch("classes.monitors.systemMonitor.MainSystem", side_effect=self.build_system),
            mock.patch.object(ProcessorTool, "get_processor_temperature", side_effect=lambda: self.temperature),
            mock.patch.object(SystemStockageTool, "is_stockage_read_only", side_effect=lambda path: path in self.readOnlyPaths),
            mock.patch("classes.monitors.systemMonitor.time", SimpleNamespace(monotonic=lambda: self.clock))
        ]:
            patch.start()
            test.addCleanup(patch.stop)
