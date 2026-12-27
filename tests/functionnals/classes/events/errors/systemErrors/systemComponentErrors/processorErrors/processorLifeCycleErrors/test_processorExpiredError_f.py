"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorExpiredError
    target = ProcessorTarget()
