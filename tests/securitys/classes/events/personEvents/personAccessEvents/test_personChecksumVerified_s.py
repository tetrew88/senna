"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_personChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonChecksumVerified
    target = PersonTarget()
