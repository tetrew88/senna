"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorReadOnlyError
    target = ProcessorTarget()
