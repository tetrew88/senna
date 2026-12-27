"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedCheckProcessorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProcessorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProcessorChecksum
    target = ProcessorTarget()
