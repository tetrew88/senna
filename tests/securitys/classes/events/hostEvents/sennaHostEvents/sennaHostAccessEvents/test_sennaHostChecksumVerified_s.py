"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostChecksumVerified
    target = SennaHostTarget()
