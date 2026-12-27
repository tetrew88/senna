"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedCheckProcessorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessorConformity
    target = ProcessorTarget()
