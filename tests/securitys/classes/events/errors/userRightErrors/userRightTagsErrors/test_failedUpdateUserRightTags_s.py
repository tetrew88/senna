"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedUpdateUserRightTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRightTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRightTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRightTags
    target = UserRightTarget()
