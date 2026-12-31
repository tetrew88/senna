"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerDeserialized
    target = ElementManagerTarget()