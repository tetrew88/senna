"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerAccessEvent
    target = ElementManagerTarget()