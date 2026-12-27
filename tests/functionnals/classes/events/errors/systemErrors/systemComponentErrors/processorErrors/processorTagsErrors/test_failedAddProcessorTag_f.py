"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedAddProcessorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProcessorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProcessorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProcessorTag
    target = ProcessorTarget()
