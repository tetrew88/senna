"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorCloned
    target = ProcessorTarget()
