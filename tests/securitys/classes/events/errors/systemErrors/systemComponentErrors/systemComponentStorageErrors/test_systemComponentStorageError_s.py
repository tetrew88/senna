"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.systemComponentStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentStorageError
    target = SystemComponentTarget()
