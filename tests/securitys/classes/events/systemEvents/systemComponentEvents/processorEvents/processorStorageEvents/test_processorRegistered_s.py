"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorRegistered
    target = ProcessorTarget()
