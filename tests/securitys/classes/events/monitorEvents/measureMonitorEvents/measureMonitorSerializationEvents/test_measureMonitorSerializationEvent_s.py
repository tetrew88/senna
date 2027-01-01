"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorSerializationEvents.measureMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorSerializationEvent
    target = MeasureMonitorTarget()