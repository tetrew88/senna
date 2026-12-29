"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.modMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorLockedError
    target = ModMonitorTarget()
