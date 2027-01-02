"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceInitialized
    target = InterfaceTarget()
