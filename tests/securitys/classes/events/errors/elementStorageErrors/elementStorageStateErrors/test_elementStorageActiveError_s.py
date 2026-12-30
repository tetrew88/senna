"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageActiveError
    target = ElementStorageTarget()