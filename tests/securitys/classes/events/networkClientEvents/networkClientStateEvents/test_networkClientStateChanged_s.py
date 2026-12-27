"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientStateChanged
    target = NetworkClientTarget()
