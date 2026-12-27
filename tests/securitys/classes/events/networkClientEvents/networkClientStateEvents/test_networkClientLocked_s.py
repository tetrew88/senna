"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStateEvents.networkClientLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientLocked
    target = NetworkClientTarget()
