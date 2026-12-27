"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorMetadataEvent
    target = ProcessorTarget()
