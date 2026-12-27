"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorActiveError
    target = ProcessorTarget()
