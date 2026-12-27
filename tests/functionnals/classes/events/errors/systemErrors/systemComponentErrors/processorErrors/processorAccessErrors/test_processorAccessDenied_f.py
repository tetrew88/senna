"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorAccessDenied
    target = ProcessorTarget()
