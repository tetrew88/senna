"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceDeserialized
    target = InterfaceTarget()
