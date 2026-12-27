"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedCheckProcessorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessorChecksum
    target = ProcessorTarget()
