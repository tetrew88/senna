"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLoadNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorLoadNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorLoadNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorLoadNormalized
    target = ProcessorTarget()
