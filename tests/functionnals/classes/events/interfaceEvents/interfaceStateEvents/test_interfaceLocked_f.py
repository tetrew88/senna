"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceLocked
    target = InterfaceTarget()
