"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMetadataEvent
    target = EventTarget()
