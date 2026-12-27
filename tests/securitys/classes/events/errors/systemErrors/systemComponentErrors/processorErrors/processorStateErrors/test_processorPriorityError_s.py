"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorPriorityError
    target = ProcessorTarget()
