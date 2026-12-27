"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedUpdateProcessorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessorTags
    target = ProcessorTarget()
