"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerStorageEvents.networkServerSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerSaved
    target = NetworkServerTarget()
