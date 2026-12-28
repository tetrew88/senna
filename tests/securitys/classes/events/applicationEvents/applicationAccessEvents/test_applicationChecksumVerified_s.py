"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationChecksumVerified
    target = ApplicationTarget()
