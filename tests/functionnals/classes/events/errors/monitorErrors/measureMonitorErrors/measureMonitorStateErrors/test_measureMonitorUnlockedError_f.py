"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorUnlockedError
    target = MeasureMonitorTarget()