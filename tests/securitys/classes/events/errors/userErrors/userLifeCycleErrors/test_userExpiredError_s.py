"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.userExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserExpiredError
    target = UserTarget()
