"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.incompatibleProcessorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProcessorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProcessorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProcessorComparison
    target = ProcessorTarget()
