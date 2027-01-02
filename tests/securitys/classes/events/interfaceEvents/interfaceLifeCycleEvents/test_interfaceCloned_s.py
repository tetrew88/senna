"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceCloned
    target = InterfaceTarget()
