"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTagAdded
    target = ChildModeTarget()
