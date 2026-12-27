"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorRefreshed
    target = ProcessorTarget()
