"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfacePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfacePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfacePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfacePriorityChanged
    target = InterfaceTarget()
