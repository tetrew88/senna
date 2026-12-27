"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientStorageEvents.networkClientSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientSaved
    target = NetworkClientTarget()
