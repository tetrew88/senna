"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerSerializationEvents.elementManagerSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerSerializationEvent
    target = ElementManagerTarget()