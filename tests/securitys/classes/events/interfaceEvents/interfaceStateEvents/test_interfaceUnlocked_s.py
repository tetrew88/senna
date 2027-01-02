"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceUnlocked
    target = InterfaceTarget()
