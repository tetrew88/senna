"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorUnlockedError
    target = ProcessorTarget()
