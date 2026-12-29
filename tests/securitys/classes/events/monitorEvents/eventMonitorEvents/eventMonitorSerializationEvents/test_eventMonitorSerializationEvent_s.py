"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorSerializationEvent
    target = EventMonitorTarget()
