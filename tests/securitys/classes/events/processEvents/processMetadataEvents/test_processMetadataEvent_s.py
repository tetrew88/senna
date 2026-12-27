"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMetadataEvent
    target = ProcessTarget()
