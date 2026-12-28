"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileUnlocked
    target = SecretKeyFileTarget()
