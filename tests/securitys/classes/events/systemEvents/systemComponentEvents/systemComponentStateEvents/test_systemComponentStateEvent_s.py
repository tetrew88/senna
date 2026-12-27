"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentStateEvent
    target = SystemComponentTarget()
