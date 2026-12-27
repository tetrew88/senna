"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorExpired
    target = ProcessorTarget()
