"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerOperationEvent
    target = ElementManagerTarget()