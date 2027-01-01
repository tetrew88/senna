"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorLifeCycleErrors.measureMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorLifeCycleError
    target = MeasureMonitorTarget()