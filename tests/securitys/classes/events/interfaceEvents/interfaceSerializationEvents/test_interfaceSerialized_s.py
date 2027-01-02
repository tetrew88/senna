"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceSerialized
    target = InterfaceTarget()
