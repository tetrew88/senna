"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessorDiff
    target = ProcessorTarget()
