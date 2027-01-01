"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStorageErrors.userRightStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightStorageError
    target = UserRightTarget()
