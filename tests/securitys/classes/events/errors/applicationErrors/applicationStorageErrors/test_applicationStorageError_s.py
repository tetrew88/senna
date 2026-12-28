"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.applicationStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationStorageError
    target = ApplicationTarget()
