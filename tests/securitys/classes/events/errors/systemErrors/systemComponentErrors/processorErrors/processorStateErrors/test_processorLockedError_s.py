"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorLockedError
    target = ProcessorTarget()
