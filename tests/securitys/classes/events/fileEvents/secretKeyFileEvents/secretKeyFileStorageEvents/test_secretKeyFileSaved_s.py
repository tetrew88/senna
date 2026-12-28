"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileSaved
    target = SecretKeyFileTarget()
