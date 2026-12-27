"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTagRemoved
    target = EventTarget()
