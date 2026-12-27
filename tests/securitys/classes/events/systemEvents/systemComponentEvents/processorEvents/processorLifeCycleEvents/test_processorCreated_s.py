"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorCreated
    target = ProcessorTarget()
