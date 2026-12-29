"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSessionExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSessionExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSessionExpired
    target = UserTarget()
