"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedAddChildModeTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddChildModeTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddChildModeTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddChildModeTag
    target = ChildModeTarget()
