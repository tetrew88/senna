"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientMetadataEvent
    target = ServerClientTarget()
