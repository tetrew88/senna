"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedInspectProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProcessor
    target = ProcessorTarget()
