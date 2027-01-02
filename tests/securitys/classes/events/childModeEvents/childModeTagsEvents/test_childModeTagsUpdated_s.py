"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTagsUpdated
    target = ChildModeTarget()
