"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.secretKeyFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileSerializationError
    target = SecretKeyFileTarget()
