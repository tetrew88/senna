"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedDisableProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProcessor
    target = ProcessorTarget()
