"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerAccessEvent
    target = ElementManagerTarget()