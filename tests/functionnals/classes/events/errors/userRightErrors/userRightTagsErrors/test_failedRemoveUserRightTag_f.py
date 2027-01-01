"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedRemoveUserRightTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveUserRightTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveUserRightTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveUserRightTag
    target = UserRightTarget()
