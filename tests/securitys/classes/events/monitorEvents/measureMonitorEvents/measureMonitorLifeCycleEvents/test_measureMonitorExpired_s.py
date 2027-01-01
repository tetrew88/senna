"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorExpired
    target = MeasureMonitorTarget()