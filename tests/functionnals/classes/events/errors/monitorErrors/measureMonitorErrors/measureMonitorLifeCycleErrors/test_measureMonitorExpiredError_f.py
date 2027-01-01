"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.measureMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorExpiredError
    target = MeasureMonitorTarget()