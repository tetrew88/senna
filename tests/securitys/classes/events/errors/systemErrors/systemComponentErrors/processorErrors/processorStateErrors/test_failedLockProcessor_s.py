"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedLockProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProcessor
    target = ProcessorTarget()
