"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerStateEvent
    target = ElementManagerTarget()