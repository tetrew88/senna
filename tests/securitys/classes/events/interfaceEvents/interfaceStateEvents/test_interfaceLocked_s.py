"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceLocked
    target = InterfaceTarget()
