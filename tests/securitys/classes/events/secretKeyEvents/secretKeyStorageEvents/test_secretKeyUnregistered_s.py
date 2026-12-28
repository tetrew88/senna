"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyUnregistered
    target = SecretKeyTarget()
