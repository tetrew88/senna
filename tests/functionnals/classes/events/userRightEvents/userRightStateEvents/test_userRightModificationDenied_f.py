"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStateEvents.userRightModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightModificationDenied
    target = UserRightTarget()
