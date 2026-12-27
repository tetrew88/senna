"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedCheckProcessorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessorConformity
    target = ProcessorTarget()
