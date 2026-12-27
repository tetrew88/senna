"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedUpdateProcessorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessorTags
    target = ProcessorTarget()
