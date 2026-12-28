"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileLoaded
    target = SecretKeyFileTarget()
