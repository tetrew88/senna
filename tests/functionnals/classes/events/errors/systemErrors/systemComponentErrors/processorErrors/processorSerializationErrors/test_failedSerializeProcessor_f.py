"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.failedSerializeProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProcessor
    target = ProcessorTarget()
