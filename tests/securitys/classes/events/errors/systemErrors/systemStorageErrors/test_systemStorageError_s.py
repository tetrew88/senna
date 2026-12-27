"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.systemStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStorageError
    target = SystemTarget()
