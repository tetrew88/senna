"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStorageEvents.userLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLoaded
    target = UserTarget()
