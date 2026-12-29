"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.userStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserStorageError
    target = UserTarget()
