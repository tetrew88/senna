"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedRemoveUserTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveUserTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveUserTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveUserTag
    target = UserTarget()
