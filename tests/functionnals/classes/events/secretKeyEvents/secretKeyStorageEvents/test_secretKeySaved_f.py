"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeySaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeySaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeySaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeySaved
    target = SecretKeyTarget()
