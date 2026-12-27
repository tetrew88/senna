"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedInspectProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProcessor
    target = ProcessorTarget()
