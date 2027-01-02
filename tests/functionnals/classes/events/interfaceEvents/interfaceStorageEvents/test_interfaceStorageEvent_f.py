"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceStorageEvent
    target = InterfaceTarget()
