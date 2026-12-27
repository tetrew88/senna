"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorTemperatureNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTemperatureNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTemperatureNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTemperatureNormalized
    target = ProcessorTarget()
