"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorLockedError
    target = MeasureMonitorTarget()