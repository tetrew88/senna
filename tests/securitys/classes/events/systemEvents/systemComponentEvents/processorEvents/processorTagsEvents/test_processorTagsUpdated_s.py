"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorTagsUpdated
    target = ProcessorTarget()
