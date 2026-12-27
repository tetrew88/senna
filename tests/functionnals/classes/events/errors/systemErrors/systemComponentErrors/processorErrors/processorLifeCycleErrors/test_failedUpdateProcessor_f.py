"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessor
    target = ProcessorTarget()
