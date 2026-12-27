"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorInitialized
    target = ProcessorTarget()
