"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedGetProcessorInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetProcessorInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetProcessorInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetProcessorInformations
    target = ProcessorTarget()
