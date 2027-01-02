"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedRemoveChildModeTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveChildModeTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveChildModeTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveChildModeTag
    target = ChildModeTarget()
