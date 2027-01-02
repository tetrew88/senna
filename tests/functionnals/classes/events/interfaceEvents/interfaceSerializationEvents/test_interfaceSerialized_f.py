"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceSerialized
    target = InterfaceTarget()
