"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProcessorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProcessorState
    target = ProcessorTarget()
