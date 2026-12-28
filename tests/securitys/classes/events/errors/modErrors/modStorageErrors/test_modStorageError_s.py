"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.modStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModStorageError
    target = ModTarget()
