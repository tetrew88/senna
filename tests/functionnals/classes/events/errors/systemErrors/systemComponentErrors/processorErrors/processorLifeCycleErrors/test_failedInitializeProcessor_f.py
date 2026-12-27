"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedInitializeProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProcessor
    target = ProcessorTarget()
