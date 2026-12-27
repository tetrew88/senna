"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTagsEvent
    target = EventTarget()
