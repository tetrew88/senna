"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientChecksumVerified
    target = ServerClientTarget()
