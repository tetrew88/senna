"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightActivated
    target = UserRightTarget()
