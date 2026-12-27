"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorTagsUpdated
    target = ProcessorTarget()
