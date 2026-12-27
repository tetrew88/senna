"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTimeToLiveUpdated
    target = ProcessorTarget()
