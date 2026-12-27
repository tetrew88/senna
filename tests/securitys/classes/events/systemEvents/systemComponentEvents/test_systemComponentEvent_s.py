"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentEvent
    target = SystemComponentTarget()
