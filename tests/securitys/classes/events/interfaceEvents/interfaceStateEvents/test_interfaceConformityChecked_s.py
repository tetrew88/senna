"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceConformityChecked
    target = InterfaceTarget()
