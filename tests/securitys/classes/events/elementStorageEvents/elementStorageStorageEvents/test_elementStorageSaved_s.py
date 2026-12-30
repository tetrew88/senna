"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageSaved
    target = ElementStorageTarget()