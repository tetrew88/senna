"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightActivated
    target = UserRightTarget()
