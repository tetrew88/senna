"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userSessionExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSessionExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSessionExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSessionExpired
    target = UserTarget()
