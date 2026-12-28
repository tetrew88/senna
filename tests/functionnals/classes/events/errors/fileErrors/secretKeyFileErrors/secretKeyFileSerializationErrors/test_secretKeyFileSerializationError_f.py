"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.secretKeyFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileSerializationError
    target = SecretKeyFileTarget()
