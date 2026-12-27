"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorLifeCycleError
    target = ProcessorTarget()
