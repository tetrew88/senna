"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedRegisterProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProcessor
    target = ProcessorTarget()
