"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessChecksumVerified
    target = PersonAccessTarget()
