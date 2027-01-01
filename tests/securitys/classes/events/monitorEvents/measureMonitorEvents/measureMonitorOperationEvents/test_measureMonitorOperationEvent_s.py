"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorOperationEvent
    target = MeasureMonitorTarget()