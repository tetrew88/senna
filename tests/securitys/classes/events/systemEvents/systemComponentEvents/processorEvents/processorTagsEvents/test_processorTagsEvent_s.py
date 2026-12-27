"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTagsEvent
    target = ProcessorTarget()
