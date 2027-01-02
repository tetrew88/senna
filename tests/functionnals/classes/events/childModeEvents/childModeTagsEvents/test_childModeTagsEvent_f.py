"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTagsEvent
    target = ChildModeTarget()
