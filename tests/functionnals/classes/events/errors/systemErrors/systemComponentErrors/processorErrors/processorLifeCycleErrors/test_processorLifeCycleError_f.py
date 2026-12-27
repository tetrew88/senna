"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.processorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorLifeCycleError
    target = ProcessorTarget()
