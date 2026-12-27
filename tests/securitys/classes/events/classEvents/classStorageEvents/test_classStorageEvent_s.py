"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassStorageEvent
    target = MainClassTarget()
