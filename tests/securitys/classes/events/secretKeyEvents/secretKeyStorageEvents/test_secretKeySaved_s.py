"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeySaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeySaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeySaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeySaved
    target = SecretKeyTarget()
