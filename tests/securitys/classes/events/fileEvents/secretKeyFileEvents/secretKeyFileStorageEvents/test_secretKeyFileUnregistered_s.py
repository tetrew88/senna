"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileUnregistered
    target = SecretKeyFileTarget()
