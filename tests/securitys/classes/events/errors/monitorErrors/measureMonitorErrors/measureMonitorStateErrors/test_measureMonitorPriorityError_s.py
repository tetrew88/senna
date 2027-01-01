"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorPriorityError
    target = MeasureMonitorTarget()