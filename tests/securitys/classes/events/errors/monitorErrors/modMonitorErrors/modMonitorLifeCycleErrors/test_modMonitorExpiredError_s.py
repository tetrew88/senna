"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.modMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorExpiredError
    target = ModMonitorTarget()
