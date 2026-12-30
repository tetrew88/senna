"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStoragePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStoragePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStoragePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStoragePriorityChanged
    target = ElementStorageTarget()