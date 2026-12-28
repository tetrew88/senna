"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileAccessDenied
    target = SecretKeyFileTarget()
