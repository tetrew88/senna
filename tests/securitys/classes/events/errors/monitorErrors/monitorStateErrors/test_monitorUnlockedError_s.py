"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorUnlockedError
    target = MonitorTarget()
