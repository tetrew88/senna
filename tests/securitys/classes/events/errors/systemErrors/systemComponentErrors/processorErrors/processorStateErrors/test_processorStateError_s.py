"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorStateError
    target = ProcessorTarget()
