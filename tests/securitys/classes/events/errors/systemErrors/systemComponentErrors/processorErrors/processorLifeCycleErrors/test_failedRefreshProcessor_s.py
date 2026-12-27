"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedRefreshProcessor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshProcessor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshProcessor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshProcessor
    target = ProcessorTarget()
