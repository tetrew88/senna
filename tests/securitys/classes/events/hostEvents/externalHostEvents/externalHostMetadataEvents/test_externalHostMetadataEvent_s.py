"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostMetadataEvent
    target = ExternalHostTarget()
