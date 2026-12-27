"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorConformityChecked
    target = ProcessorTarget()
