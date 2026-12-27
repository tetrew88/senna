"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerMetadataEvent
    target = NetworkServerTarget()
