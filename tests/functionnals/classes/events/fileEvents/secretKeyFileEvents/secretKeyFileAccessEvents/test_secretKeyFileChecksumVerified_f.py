"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileChecksumVerified
    target = SecretKeyFileTarget()
