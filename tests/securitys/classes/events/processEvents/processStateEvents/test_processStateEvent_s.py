"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStateEvent
    target = ProcessTarget()
