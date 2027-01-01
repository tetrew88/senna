"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorStateError
    target = MeasureMonitorTarget()