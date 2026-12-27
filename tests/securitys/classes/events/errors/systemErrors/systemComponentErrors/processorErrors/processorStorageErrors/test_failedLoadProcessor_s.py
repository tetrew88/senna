"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedLoadProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProcessor
    target = ProcessorTarget()
