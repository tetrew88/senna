"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorLifeCycleEvent
    target = ProcessorTarget()
