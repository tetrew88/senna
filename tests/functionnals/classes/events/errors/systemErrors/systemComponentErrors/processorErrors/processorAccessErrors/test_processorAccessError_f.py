"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorAccessError
    target = ProcessorTarget()
