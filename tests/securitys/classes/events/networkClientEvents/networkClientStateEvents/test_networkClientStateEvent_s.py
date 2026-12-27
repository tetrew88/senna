"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStateEvent
    target = NetworkClientTarget()
