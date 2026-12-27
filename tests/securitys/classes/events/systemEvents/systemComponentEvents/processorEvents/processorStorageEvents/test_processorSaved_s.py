"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorSaved
    target = ProcessorTarget()
