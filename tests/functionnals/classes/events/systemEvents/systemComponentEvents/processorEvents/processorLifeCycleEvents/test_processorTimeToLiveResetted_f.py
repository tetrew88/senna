"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTimeToLiveResetted
    target = ProcessorTarget()
