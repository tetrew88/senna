"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorStateEvent
    target = ProcessorTarget()
