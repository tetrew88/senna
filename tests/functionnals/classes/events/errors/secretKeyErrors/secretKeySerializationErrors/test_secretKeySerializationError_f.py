"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.secretKeySerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeySerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeySerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeySerializationError
    target = SecretKeyTarget()
