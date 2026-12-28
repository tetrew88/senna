"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileUnlockedError
    target = SecretKeyFileTarget()
