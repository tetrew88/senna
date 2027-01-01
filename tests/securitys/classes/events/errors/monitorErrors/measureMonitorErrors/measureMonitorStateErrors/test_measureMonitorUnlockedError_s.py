"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorUnlockedError
    target = MeasureMonitorTarget()