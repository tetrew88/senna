"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTimeToLiveUpdated
    target = ProcessorTarget()
