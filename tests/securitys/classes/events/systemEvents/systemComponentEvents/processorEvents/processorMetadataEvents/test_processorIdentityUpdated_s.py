"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorIdentityUpdated
    target = ProcessorTarget()
