"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorExpiredError
    target = ProcessorTarget()
