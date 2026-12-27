"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorModificationDenied
    target = ProcessorTarget()
