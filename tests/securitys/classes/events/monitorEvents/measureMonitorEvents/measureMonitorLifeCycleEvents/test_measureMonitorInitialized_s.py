"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorInitialized
    target = MeasureMonitorTarget()