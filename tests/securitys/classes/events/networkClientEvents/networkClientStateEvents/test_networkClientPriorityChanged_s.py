"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientPriorityChanged
    target = NetworkClientTarget()
