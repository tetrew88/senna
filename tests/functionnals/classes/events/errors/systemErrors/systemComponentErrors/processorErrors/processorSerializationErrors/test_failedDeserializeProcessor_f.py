"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedDeserializeProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProcessor
    target = ProcessorTarget()
