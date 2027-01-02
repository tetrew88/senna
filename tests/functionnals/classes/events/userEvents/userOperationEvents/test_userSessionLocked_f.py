"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSessionLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSessionLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSessionLocked
    target = UserTarget()
