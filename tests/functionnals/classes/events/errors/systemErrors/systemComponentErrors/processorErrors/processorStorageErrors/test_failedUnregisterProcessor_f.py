"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedUnregisterProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProcessor
    target = ProcessorTarget()
