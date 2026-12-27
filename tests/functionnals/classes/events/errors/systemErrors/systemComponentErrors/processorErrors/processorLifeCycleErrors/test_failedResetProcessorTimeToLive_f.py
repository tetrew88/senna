"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedResetProcessorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProcessorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProcessorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProcessorTimeToLive
    target = ProcessorTarget()
