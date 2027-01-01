"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.measureMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorExpiredError
    target = MeasureMonitorTarget()