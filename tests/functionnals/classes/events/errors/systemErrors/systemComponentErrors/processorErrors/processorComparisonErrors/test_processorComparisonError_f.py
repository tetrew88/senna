"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorComparisonErrors.processorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorComparisonError
    target = ProcessorTarget()
