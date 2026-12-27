"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverheated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorOverheated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorOverheated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorOverheated
    target = ProcessorTarget()
