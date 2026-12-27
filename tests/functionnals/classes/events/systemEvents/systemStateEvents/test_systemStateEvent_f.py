"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStateEvent
    target = SystemTarget()
