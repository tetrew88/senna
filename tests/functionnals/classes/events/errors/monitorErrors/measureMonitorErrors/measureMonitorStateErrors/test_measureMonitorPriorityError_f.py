"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorPriorityError
    target = MeasureMonitorTarget()