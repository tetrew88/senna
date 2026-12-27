"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStateEvents.networkServerStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerStateEvent
    target = NetworkServerTarget()
