"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAccessErrors.measureMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorAccessError
    target = MeasureMonitorTarget()