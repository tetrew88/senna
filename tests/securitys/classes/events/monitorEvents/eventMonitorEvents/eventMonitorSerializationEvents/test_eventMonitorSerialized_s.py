"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorSerializationEvents.eventMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorSerialized
    target = EventMonitorTarget()
