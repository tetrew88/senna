"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessOperationEvent
    target = ProcessTarget()
