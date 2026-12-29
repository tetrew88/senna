"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_userChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserChecksumVerified
    target = UserTarget()
