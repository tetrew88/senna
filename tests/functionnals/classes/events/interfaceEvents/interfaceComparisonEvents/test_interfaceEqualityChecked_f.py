"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceEqualityChecked
    target = InterfaceTarget()
