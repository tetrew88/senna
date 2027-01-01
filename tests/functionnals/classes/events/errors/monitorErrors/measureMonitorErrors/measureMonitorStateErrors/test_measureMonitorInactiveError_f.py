"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorInactiveError
    target = MeasureMonitorTarget()