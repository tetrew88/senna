"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientAccessEvents.serverClientChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientChecksumVerified
    target = ServerClientTarget()
