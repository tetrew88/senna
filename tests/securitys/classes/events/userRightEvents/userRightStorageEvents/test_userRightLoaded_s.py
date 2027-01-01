"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightLoaded
    target = UserRightTarget()
