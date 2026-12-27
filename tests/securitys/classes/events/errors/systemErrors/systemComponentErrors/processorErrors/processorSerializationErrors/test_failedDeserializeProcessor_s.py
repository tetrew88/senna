"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedDeserializeProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProcessor
    target = ProcessorTarget()
