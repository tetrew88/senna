"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStorageEvents.interfaceSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceSaved
    target = InterfaceTarget()
