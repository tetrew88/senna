"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_userModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserModificationDenied
    target = UserTarget()
