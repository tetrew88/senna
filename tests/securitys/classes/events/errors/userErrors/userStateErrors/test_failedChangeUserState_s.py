"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedChangeUserState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserState
    target = UserTarget()
