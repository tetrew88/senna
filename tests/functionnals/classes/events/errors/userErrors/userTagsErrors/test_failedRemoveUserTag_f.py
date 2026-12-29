"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedRemoveUserTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveUserTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveUserTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveUserTag
    target = UserTarget()
