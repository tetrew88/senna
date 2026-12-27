"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerAccessEvent
    target = NetworkServerTarget()
