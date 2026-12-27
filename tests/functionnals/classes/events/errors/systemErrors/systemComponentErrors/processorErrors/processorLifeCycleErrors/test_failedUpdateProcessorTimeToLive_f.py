"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessorTimeToLive
    target = ProcessorTarget()
