"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessMetadataEvent
    target = ExternalProcessTarget()
