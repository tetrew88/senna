"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorActiveError
    target = ProcessorTarget()
