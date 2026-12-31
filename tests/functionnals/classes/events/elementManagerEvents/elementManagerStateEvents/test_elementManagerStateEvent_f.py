"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerStateEvent
    target = ElementManagerTarget()