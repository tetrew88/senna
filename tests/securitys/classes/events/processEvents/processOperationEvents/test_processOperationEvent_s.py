"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessOperationEvent
    target = ProcessTarget()
