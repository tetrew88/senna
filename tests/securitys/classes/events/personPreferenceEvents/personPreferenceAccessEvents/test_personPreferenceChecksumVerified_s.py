"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceChecksumVerified
    target = PersonPreferenceTarget()
