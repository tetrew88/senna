"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorUnlockedError
    target = ProcessorTarget()
