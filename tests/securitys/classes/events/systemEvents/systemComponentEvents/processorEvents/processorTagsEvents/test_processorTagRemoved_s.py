"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTagRemoved
    target = ProcessorTarget()
