"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorConformityChecked
    target = ProcessorTarget()
