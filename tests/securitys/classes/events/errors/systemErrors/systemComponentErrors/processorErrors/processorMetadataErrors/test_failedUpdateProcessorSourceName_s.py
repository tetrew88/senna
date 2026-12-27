"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessorSourceName
    target = ProcessorTarget()
