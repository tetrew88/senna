"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTagRemoved
    target = ProcessorTarget()
