"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorSerializationEvent
    target = EventMonitorTarget()
