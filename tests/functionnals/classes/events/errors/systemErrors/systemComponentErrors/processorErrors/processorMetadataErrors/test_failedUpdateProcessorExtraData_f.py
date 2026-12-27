"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessorExtraData
    target = ProcessorTarget()
