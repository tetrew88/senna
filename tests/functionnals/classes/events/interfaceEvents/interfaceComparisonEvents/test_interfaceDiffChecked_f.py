"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceDiffChecked
    target = InterfaceTarget()
