"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageUnlocked
    target = ElementStorageTarget()