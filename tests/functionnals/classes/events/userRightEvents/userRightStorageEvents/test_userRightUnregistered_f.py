"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightStorageEvents.userRightUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightUnregistered
    target = UserRightTarget()
