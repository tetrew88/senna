"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorMetadataEvents.eventMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorMetadataEvent
    target = EventMonitorTarget()
