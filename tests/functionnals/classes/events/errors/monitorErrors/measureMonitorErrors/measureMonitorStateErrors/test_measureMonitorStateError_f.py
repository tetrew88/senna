"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorStateError
    target = MeasureMonitorTarget()