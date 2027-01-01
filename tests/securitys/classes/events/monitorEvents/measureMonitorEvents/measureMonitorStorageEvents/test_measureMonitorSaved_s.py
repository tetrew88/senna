"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStorageEvents.measureMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorSaved
    target = MeasureMonitorTarget()