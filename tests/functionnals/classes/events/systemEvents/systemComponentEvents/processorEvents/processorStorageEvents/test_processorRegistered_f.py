"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorRegistered
    target = ProcessorTarget()
