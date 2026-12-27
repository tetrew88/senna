"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorLockedError
    target = ProcessorTarget()
