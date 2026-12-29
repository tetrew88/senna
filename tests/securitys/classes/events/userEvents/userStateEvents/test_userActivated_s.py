"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserActivated
    target = UserTarget()
