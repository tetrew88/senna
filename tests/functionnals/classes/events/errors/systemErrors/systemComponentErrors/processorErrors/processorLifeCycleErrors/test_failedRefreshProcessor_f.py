"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedRefreshProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshProcessor
    target = ProcessorTarget()
