"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedRemoveProcessorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProcessorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProcessorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProcessorTag
    target = ProcessorTarget()
