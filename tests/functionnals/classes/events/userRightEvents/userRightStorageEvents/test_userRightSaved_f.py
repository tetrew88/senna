"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightSaved
    target = UserRightTarget()
