"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerStorageEvent
    target = NetworkServerTarget()
