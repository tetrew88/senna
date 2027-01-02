"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfacePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfacePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfacePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfacePriorityChanged
    target = InterfaceTarget()
