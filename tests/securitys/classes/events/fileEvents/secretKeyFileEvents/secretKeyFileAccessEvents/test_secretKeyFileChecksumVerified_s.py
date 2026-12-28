"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileChecksumVerified
    target = SecretKeyFileTarget()
