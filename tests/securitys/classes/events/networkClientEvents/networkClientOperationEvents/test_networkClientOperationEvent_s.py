"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientOperationEvent
    target = NetworkClientTarget()
