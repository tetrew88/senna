"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorTemperatureNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTemperatureNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTemperatureNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTemperatureNormalized
    target = ProcessorTarget()
