"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceOperationEvents.interfaceCrashed import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceCrashed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceCrashed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceCrashed
    target = InterfaceTarget()
