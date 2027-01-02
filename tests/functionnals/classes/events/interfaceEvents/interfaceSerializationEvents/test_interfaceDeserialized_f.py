"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceSerializationEvents.interfaceDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceDeserialized
    target = InterfaceTarget()
