"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorStateEvent
    target = MeasureMonitorTarget()