"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTagsEvent
    target = ProcessorTarget()
