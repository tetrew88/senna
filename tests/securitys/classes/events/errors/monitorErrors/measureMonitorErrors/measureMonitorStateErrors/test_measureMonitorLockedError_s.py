"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorLockedError
    target = MeasureMonitorTarget()