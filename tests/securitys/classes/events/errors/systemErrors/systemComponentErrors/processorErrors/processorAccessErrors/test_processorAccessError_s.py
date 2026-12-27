"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorAccessError
    target = ProcessorTarget()
