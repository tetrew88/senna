"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorMetadataEvent
    target = EventMonitorTarget()
