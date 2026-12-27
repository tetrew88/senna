"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorExtraDataUpdated
    target = ProcessorTarget()
