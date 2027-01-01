"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_busChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusChecksumVerified
    target = BusTarget()
