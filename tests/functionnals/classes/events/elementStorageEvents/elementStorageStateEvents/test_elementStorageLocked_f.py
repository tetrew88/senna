"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageLocked
    target = ElementStorageTarget()