"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerOperationEvents.networkServerOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerOperationEvent
    target = NetworkServerTarget()
