"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedAddChildModeTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddChildModeTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddChildModeTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddChildModeTag
    target = ChildModeTarget()
