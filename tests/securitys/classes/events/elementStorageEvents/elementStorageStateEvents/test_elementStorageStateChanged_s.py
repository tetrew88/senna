"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageStateChanged
    target = ElementStorageTarget()