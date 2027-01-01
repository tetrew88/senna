"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorActiveError
    target = MeasureMonitorTarget()