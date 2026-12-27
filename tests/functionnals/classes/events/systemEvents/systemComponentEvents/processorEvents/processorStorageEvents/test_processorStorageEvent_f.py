"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorStorageEvent
    target = ProcessorTarget()
