"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.failedAddUserTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddUserTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddUserTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddUserTag
    target = UserTarget()
