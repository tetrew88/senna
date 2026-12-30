"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageUnregistered
    target = ElementStorageTarget()