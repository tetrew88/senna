"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventTagsEvents.eventTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTagsUpdated
    target = EventTarget()
