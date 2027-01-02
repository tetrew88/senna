"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceChecksumVerified
    target = PersonPreferenceTarget()
