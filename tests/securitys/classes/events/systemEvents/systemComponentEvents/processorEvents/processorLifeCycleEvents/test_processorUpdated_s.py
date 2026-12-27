"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorUpdated
    target = ProcessorTarget()
