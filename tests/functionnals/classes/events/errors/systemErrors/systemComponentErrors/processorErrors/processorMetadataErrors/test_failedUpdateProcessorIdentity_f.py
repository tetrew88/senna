"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessorIdentity
    target = ProcessorTarget()
