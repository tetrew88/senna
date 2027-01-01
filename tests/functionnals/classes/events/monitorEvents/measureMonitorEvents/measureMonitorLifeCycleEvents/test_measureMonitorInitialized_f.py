"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorInitialized
    target = MeasureMonitorTarget()