"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileStateError
    target = SecretKeyFileTarget()
