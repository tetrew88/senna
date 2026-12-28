"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileLockedError
    target = SecretKeyFileTarget()
