"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedAddProcessorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProcessorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProcessorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProcessorTag
    target = ProcessorTarget()
