"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageDiffChecked
    target = ElementStorageTarget()