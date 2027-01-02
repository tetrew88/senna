"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTagRemoved
    target = ChildModeTarget()
