"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCreateProcessor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProcessor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProcessor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProcessor
    target = ProcessorTarget()
