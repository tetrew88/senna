"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedDisableProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProcessor
    target = ProcessorTarget()
