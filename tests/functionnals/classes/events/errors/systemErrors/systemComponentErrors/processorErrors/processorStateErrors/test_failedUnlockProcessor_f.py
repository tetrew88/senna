"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedUnlockProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProcessor
    target = ProcessorTarget()
