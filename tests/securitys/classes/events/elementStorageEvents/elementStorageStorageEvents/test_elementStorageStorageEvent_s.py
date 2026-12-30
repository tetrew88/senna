"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageStorageEvent
    target = ElementStorageTarget()