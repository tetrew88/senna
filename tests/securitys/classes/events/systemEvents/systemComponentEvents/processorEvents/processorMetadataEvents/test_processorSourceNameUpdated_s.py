"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorSourceNameUpdated
    target = ProcessorTarget()
