"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorAccessDenied
    target = ProcessorTarget()
