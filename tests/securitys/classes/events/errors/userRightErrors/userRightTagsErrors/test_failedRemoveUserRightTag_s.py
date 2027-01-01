"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedRemoveUserRightTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveUserRightTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveUserRightTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveUserRightTag
    target = UserRightTarget()
