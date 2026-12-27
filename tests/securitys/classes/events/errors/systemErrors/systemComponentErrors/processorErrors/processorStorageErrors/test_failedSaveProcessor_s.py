"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedSaveProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProcessor
    target = ProcessorTarget()
