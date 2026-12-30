"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageDiffChecked
    target = ElementStorageTarget()