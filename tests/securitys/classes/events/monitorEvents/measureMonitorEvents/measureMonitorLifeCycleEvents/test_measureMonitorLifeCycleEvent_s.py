"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorLifeCycleEvent
    target = MeasureMonitorTarget()