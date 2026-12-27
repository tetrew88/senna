"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessorDescription
    target = ProcessorTarget()
