"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.childModeTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTagsError
    target = ChildModeTarget()
