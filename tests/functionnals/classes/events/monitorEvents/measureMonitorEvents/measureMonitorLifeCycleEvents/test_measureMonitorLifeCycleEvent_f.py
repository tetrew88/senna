"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorLifeCycleEvent
    target = MeasureMonitorTarget()