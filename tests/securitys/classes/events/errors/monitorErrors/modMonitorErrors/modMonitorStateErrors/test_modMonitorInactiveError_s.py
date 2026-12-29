"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorInactiveError
    target = ModMonitorTarget()
