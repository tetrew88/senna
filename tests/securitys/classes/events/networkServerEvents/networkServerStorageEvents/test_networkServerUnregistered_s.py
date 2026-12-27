"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerUnregistered
    target = NetworkServerTarget()
