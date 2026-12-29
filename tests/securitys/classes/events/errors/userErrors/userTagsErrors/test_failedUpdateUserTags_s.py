"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedUpdateUserTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserTags
    target = UserTarget()
