"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedResetProcessorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProcessorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProcessorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProcessorTimeToLive
    target = ProcessorTarget()
