"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverheated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorOverheated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorOverheated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorOverheated
    target = ProcessorTarget()
