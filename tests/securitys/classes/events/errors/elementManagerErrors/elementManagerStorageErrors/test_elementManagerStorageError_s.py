"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStorageErrors.elementManagerStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerStorageError
    target = ElementManagerTarget()