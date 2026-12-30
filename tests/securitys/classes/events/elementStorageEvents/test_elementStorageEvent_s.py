"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageEvent
    target = ElementStorageTarget()