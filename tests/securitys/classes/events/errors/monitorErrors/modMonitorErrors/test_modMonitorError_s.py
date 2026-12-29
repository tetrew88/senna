"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorError
    target = ModMonitorTarget()
