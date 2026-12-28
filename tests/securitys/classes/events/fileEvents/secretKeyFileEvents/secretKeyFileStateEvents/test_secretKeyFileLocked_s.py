"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileLocked
    target = SecretKeyFileTarget()
