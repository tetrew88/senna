"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorSerializationErrors.processorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorSerializationError
    target = ProcessorTarget()
