"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientUnregistered
    target = NetworkClientTarget()
