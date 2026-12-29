"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userLifeCycleEvents.userUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserUpdated
    target = UserTarget()
