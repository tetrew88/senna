"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorError
    target = ProcessorTarget()
