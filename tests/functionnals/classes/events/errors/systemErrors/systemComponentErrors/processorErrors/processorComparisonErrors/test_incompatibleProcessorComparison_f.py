"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.incompatibleProcessorComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleProcessorComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleProcessorComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleProcessorComparison
    target = ProcessorTarget()
