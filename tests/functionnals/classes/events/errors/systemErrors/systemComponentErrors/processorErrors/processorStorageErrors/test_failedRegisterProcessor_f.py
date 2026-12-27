"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedRegisterProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProcessor
    target = ProcessorTarget()
