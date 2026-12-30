"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageEqualityChecked
    target = ElementStorageTarget()