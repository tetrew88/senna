"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedCloneUser import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneUser_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneUser

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneUser
    target = UserTarget()
