"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.invalidProcessorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProcessorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProcessorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProcessorChecksum
    target = ProcessorTarget()
