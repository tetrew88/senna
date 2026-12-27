"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedLoadProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProcessor
    target = ProcessorTarget()
