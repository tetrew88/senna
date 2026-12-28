"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileActiveError
    target = SecretKeyFileTarget()
