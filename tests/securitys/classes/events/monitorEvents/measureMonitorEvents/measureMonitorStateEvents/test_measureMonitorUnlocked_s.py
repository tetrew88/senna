"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorUnlocked
    target = MeasureMonitorTarget()