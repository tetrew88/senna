"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorInspected
    target = ProcessorTarget()
