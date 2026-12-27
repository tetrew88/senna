"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.invalidProcessorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProcessorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProcessorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProcessorChecksum
    target = ProcessorTarget()
