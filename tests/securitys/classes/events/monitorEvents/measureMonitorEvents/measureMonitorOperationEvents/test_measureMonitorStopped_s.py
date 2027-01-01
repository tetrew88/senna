"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorStopped
    target = MeasureMonitorTarget()