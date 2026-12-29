"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserCreated
    target = UserTarget()
