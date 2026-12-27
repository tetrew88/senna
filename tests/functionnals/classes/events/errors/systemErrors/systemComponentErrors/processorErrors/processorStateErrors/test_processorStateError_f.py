"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorStateError
    target = ProcessorTarget()
