"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerAccessEvents.networkServerChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerChecksumVerified
    target = NetworkServerTarget()
