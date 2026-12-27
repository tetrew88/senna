"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorLifeCycleEvent
    target = ProcessorTarget()
