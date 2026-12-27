"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedRemoveProcessorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProcessorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProcessorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProcessorTag
    target = ProcessorTarget()
