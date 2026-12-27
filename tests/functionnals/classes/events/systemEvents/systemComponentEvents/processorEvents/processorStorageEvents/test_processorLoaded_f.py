"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorLoaded
    target = ProcessorTarget()
