"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTagAdded
    target = ChildModeTarget()
