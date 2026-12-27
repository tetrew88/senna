"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessorExtraData
    target = ProcessorTarget()
