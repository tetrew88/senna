"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTagAdded
    target = EventTarget()
