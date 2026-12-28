"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModStateEvent
    target = ModTarget()
