"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorSaved
    target = ProcessorTarget()
