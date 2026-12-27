"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCloneProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProcessor
    target = ProcessorTarget()
