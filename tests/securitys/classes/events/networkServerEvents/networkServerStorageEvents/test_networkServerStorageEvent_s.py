"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStorageEvent
    target = NetworkServerTarget()
