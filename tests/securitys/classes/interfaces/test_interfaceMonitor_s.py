"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.interfaceMonitor import *
from tests.commons.testHelpers.testInterfaces import *

class Test_interfaceMonitor_s(InterfacesTests, unittest.TestCase):
    """
        security testing class of the InterfaceMonitor

            heritage:
                InterfacesTests

            test list:
                the interface and the programs are never saved
    """

    def test_security_never_saved(self):
        monitor = InterfaceMonitor(monitorName="tests", readOnly=False)
        monitor.set_interface(self)
        monitor.set_spare_process(SennaProcess(processCommand=["python", "jeton-secret"], readOnly=False))
        assert "jeton-secret" not in str(monitor) + str(monitor.to_dict())
