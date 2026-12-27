"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorCloned
    target = ProcessorTarget()
