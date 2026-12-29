"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorUnlockedError
    target = ModMonitorTarget()
