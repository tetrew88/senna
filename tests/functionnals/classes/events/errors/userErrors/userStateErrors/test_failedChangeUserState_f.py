"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedChangeUserState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserState
    target = UserTarget()
