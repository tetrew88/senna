"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientConnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientConnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientConnected
    target = NetworkClientTarget()
