"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageUnlockedError
    target = ElementStorageTarget()