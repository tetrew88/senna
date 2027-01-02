"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTagsEvent
    target = ChildModeTarget()
