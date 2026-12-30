"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageComparisonErrors.elementStorageComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageComparisonError
    target = ElementStorageTarget()