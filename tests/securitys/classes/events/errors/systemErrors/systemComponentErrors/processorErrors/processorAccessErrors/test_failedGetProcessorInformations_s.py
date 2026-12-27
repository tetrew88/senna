"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedGetProcessorInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetProcessorInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetProcessorInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetProcessorInformations
    target = ProcessorTarget()
