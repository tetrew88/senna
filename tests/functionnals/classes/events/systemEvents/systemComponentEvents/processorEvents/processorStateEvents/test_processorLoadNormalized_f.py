"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLoadNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorLoadNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorLoadNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorLoadNormalized
    target = ProcessorTarget()
