"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyRegistered
    target = SecretKeyTarget()
