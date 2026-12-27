"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessorEquality
    target = ProcessorTarget()
