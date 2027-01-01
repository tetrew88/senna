"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorStateChanged
    target = MeasureMonitorTarget()