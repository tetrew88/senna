"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceAccessEvents.interfaceInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceInspected
    target = InterfaceTarget()
