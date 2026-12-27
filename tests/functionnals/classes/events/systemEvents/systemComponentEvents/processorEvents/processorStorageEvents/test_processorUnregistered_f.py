"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorUnregistered
    target = ProcessorTarget()
