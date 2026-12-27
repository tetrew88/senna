"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorMetadataEvent
    target = ProcessorTarget()
