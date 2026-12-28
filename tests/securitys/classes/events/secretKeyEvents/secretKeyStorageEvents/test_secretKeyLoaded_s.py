"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyLoaded
    target = SecretKeyTarget()
