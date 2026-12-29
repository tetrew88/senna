"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorDeserialized
    target = EventMonitorTarget()
