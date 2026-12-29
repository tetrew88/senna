"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRegistered
    target = UserTarget()
