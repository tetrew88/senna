"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyChecksumVerified
    target = SecretKeyTarget()
