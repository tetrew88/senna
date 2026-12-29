"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStorageErrors.userStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserStorageError
    target = UserTarget()
