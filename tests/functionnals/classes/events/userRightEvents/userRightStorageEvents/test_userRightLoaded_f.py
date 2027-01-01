"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightLoaded
    target = UserRightTarget()
