"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.childModeTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTagsError
    target = ChildModeTarget()
