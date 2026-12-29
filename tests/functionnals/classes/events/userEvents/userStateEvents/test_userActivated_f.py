"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserActivated
    target = UserTarget()
