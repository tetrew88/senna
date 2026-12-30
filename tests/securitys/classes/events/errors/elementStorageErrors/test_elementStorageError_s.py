"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageError
    target = ElementStorageTarget()