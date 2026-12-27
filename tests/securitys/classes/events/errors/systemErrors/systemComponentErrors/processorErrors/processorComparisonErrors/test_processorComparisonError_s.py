"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.processorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorComparisonError
    target = ProcessorTarget()
