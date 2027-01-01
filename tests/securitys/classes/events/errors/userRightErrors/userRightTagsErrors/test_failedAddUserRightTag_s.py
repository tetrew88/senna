"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedAddUserRightTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddUserRightTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddUserRightTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddUserRightTag
    target = UserRightTarget()
