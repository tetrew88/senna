"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorInactiveError
    target = ProcessorTarget()
