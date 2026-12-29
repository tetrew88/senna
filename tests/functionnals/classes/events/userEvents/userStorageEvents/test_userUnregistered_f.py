"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_userUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserUnregistered
    target = UserTarget()
