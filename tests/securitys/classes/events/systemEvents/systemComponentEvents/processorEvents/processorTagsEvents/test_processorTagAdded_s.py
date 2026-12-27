"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTagAdded
    target = ProcessorTarget()
