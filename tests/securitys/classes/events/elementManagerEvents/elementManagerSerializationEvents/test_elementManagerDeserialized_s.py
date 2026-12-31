"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerDeserialized
    target = ElementManagerTarget()