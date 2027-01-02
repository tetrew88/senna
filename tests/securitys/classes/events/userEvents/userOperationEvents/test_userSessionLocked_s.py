"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSessionLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSessionLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSessionLocked
    target = UserTarget()
