"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightModificationDenied
    target = UserRightTarget()
