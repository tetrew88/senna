"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStorageErrors.personStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonStorageError
    target = PersonTarget()
