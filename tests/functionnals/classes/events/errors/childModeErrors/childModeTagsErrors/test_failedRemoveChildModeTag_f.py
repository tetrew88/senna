"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedRemoveChildModeTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveChildModeTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveChildModeTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveChildModeTag
    target = ChildModeTarget()
