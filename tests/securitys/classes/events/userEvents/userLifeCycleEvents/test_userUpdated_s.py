"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserUpdated
    target = UserTarget()
