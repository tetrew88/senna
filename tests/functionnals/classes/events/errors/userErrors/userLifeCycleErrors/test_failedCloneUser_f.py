"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.failedCloneUser import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneUser_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneUser

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneUser
    target = UserTarget()
