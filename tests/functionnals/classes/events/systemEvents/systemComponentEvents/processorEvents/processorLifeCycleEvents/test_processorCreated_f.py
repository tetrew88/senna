"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorCreated
    target = ProcessorTarget()
