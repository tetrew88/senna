"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCreateProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProcessor
    target = ProcessorTarget()
