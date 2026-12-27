"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerChecksumVerified
    target = NetworkServerTarget()
