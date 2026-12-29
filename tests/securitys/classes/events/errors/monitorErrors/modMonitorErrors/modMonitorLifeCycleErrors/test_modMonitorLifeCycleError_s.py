"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.modMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorLifeCycleError
    target = ModMonitorTarget()
