"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMetadataEvent
    target = EventTarget()
