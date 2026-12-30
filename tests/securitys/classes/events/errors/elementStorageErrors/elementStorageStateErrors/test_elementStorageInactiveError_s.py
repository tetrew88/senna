"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.elementStorageInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageInactiveError
    target = ElementStorageTarget()