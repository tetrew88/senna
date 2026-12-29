"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedAddUserTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddUserTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddUserTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddUserTag
    target = UserTarget()
