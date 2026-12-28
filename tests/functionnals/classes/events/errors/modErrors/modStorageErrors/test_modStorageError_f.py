"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.modStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModStorageError
    target = ModTarget()
