"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageReadOnlyError
    target = ElementStorageTarget()