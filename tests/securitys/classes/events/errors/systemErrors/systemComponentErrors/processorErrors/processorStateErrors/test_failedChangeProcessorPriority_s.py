"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProcessorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProcessorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProcessorPriority
    target = ProcessorTarget()
