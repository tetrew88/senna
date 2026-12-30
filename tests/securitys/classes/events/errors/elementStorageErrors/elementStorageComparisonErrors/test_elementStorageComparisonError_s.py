"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.elementStorageComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageComparisonError
    target = ElementStorageTarget()