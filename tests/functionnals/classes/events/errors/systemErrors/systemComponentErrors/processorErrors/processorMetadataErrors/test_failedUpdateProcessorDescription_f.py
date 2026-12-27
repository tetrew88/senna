"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessorDescription
    target = ProcessorTarget()
