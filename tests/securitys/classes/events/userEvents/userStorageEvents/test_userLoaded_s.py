"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_userLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserLoaded
    target = UserTarget()
