"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProcessorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProcessorPriority
    target = ProcessorTarget()
