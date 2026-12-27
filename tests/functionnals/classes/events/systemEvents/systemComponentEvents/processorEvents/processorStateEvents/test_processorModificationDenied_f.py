"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorModificationDenied
    target = ProcessorTarget()
