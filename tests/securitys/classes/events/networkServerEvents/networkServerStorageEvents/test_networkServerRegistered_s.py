"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerRegistered
    target = NetworkServerTarget()
