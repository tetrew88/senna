"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.processorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorSerializationError
    target = ProcessorTarget()
