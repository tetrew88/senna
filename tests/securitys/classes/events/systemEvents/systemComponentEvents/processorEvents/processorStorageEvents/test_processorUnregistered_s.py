"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorUnregistered
    target = ProcessorTarget()
