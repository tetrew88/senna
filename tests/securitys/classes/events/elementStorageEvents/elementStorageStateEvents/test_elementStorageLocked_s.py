"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageLocked
    target = ElementStorageTarget()