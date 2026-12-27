"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedActivateProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProcessor
    target = ProcessorTarget()
