"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileReadOnlyError
    target = SecretKeyFileTarget()
