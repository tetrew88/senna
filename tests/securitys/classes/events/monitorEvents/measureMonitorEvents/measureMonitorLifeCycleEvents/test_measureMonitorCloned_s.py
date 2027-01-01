"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorCloned
    target = MeasureMonitorTarget()