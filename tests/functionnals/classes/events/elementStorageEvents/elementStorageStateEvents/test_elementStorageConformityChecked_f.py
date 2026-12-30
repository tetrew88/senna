"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageConformityChecked
    target = ElementStorageTarget()