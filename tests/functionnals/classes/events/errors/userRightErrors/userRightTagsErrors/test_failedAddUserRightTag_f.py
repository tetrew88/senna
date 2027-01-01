"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.failedAddUserRightTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddUserRightTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddUserRightTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddUserRightTag
    target = UserRightTarget()
