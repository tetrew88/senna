"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userLifeCycleErrors.userLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLifeCycleError
    target = UserTarget()
