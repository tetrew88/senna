"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorActivated
    target = ProcessorTarget()
