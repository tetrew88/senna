"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorPriorityChanged
    target = MeasureMonitorTarget()