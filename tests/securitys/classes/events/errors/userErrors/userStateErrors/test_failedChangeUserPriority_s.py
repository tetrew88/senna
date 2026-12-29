"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedChangeUserPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserPriority
    target = UserTarget()
