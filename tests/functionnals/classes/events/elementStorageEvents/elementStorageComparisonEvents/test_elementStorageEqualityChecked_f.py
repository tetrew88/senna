"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageEqualityChecked
    target = ElementStorageTarget()