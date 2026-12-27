"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedUnregisterProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProcessor
    target = ProcessorTarget()
