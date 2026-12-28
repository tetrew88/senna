"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModOperationEvent
    target = ModTarget()
