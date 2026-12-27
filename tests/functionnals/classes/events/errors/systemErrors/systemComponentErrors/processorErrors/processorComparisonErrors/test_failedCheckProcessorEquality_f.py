"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessorEquality
    target = ProcessorTarget()
