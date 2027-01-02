"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeTagsEvents.childModeTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTagsUpdated
    target = ChildModeTarget()
