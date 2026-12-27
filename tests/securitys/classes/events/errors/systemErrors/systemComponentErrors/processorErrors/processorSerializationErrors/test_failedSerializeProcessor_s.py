"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedSerializeProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProcessor
    target = ProcessorTarget()
