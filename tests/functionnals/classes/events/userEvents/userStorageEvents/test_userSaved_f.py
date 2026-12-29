"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSaved
    target = UserTarget()
