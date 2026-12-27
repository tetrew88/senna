"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedInitializeProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProcessor
    target = ProcessorTarget()
