"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileRegistered
    target = SecretKeyFileTarget()
