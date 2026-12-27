"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientAccessEvent
    target = NetworkClientTarget()
