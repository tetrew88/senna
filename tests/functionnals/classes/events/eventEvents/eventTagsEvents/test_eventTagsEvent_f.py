"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTagsEvent
    target = EventTarget()
