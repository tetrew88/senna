"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientMetadataEvent
    target = NetworkClientTarget()
