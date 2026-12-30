"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageStateError
    target = ElementStorageTarget()