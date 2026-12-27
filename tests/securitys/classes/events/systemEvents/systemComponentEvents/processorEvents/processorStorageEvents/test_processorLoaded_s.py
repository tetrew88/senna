"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorLoaded
    target = ProcessorTarget()
