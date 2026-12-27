"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessorTimeToLive
    target = ProcessorTarget()
