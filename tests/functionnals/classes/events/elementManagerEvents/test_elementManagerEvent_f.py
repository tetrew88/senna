"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerEvent
    target = ElementManagerTarget()