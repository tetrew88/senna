"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceExpired
    target = InterfaceTarget()
