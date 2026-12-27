"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientRegistered
    target = NetworkClientTarget()
