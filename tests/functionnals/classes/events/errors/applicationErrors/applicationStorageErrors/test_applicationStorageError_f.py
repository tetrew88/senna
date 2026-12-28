"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStorageErrors.applicationStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationStorageError
    target = ApplicationTarget()
