"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceEqualityChecked
    target = InterfaceTarget()
