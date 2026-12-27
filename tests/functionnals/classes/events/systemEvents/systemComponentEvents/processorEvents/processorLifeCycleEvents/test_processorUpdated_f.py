"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorUpdated
    target = ProcessorTarget()
