"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.elementStorageAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageAccessError
    target = ElementStorageTarget()