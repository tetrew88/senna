"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageSaved
    target = ElementStorageTarget()