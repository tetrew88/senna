"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_userDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserDisabled
    target = UserTarget()
