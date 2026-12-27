"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorExpired
    target = ProcessorTarget()
