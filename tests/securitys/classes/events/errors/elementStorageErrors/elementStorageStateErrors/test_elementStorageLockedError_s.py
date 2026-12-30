"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageLockedError
    target = ElementStorageTarget()