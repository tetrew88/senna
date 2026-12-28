"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyChecksumVerified
    target = SecretKeyTarget()
