"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerOperationEvent
    target = ElementManagerTarget()