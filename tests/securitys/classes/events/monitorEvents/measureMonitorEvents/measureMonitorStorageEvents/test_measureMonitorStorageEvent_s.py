"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorStorageEvent
    target = MeasureMonitorTarget()