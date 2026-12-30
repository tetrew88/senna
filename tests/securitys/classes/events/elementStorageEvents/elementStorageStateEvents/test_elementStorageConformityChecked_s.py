"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageConformityChecked
    target = ElementStorageTarget()