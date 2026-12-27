"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientMetadataEvent
    target = ServerClientTarget()
