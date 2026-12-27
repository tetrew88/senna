"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.failedCheckProcessorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessorDiff
    target = ProcessorTarget()
