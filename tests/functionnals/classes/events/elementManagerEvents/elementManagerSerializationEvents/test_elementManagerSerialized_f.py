"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerSerialized
    target = ElementManagerTarget()