"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTagRemoved
    target = ChildModeTarget()
