"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.userRightStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightStorageError
    target = UserRightTarget()
