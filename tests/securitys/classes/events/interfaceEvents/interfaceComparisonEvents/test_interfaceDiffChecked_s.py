"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceDiffChecked
    target = InterfaceTarget()
