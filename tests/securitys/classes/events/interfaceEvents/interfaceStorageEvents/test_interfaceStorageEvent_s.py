"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceStorageEvent
    target = InterfaceTarget()
