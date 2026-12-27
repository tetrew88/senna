"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessEvent
    target = ProcessTarget()
