"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceStateChanged
    target = InterfaceTarget()
