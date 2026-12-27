"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedUnlockProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProcessor
    target = ProcessorTarget()
