"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userAccessEvents.userChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_userChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserChecksumVerified
    target = UserTarget()
