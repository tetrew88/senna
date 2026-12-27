"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorActivated
    target = ProcessorTarget()
