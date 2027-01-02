"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceRestartLimitReached import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceRestartLimitReached_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceRestartLimitReached

            heritage:
                CommonTargetEventTests_f

            test scenarios (in addition to the inherited tests):
                interface given up
    """

    eventClass = InterfaceRestartLimitReached
    target = InterfaceTarget()

    def test_scenario_interface_given_up(self):
        # the real programs are started by the tests of the InterfaceMonitor
        targetInterface = Interface(interfaceName="weather", readOnly=False)
        targetInterface.get_interface_state = lambda: INTERFACE_CRASHED

        err = InterfaceRestartLimitReached(restartCount=5, restartPeriod=600.0, readOnly=False)
        assert err.set_target_from_interface(targetInterface) == True

        received = InterfaceRestartLimitReached.__init_from_bytes__(err.to_bytes())
        assert received == err
        assert received.interfaceAction == "restart"
        assert received.restartCount == 5
        assert received.restartPeriod == 600.0
        assert received.targetInterfaceName == "weather"
        assert received.targetInterfaceState == "crashed"
