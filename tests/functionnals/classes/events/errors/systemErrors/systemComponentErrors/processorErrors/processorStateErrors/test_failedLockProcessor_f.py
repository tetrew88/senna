"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedLockProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProcessor
    target = ProcessorTarget()
