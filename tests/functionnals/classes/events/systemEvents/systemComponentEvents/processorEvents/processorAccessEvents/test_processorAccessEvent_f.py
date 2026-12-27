"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorAccessEvent
    target = ProcessorTarget()
