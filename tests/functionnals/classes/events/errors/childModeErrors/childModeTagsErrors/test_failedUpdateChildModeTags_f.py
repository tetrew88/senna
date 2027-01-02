"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeTagsErrors.failedUpdateChildModeTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateChildModeTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateChildModeTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateChildModeTags
    target = ChildModeTarget()
