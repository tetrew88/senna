"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedUpdateChildModeTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateChildModeTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateChildModeTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateChildModeTags
    target = ChildModeTarget()
