"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedUpdateUserTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserTags
    target = UserTarget()
