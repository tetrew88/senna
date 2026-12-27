"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientLifeCycleEvent
    target = NetworkClientTarget()
