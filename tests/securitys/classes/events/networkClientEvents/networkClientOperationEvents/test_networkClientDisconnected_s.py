"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientDisconnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientDisconnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientDisconnected
    target = NetworkClientTarget()
