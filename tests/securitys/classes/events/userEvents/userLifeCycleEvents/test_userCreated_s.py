"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserCreated
    target = UserTarget()
