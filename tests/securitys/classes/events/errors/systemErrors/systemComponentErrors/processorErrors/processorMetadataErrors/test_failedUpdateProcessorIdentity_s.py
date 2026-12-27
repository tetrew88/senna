"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessorIdentity
    target = ProcessorTarget()
