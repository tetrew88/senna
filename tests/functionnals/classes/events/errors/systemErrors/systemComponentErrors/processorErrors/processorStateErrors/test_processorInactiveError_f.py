"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorInactiveError
    target = ProcessorTarget()
