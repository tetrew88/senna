"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorEvent
    target = MeasureMonitorTarget()