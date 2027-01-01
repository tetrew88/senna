"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.measureMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorLifeCycleError
    target = MeasureMonitorTarget()