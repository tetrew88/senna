"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientLifeCycleEvents.networkClientExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientExpired
    target = NetworkClientTarget()
