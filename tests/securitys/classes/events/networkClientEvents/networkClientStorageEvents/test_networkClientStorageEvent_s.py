"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStorageEvent
    target = NetworkClientTarget()
