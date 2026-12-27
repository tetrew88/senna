"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedSaveProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProcessor
    target = ProcessorTarget()
