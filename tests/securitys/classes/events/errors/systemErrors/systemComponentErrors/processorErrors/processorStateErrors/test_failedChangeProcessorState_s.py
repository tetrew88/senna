"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProcessorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProcessorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProcessorState
    target = ProcessorTarget()
