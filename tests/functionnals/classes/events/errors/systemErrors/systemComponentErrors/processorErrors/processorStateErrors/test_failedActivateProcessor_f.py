"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedActivateProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProcessor
    target = ProcessorTarget()
