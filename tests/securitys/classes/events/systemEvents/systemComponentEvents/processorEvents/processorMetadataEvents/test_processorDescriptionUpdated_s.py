"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorDescriptionUpdated
    target = ProcessorTarget()
