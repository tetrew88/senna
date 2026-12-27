"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientAccessEvents.networkClientChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientChecksumVerified
    target = NetworkClientTarget()
