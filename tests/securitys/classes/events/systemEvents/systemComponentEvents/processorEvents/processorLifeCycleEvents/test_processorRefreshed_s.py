"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorRefreshed
    target = ProcessorTarget()
