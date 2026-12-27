"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorReadOnlyError
    target = ProcessorTarget()
