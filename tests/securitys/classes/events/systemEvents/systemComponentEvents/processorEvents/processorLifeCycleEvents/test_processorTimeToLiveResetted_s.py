"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTimeToLiveResetted
    target = ProcessorTarget()
