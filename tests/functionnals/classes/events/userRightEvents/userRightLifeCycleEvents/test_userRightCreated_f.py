"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightLifeCycleEvents.userRightCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightCreated
    target = UserRightTarget()
