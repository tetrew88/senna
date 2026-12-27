"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorDescriptionUpdated
    target = ProcessorTarget()
