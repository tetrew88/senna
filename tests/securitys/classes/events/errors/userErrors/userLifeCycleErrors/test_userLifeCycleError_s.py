"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.userLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLifeCycleError
    target = UserTarget()
