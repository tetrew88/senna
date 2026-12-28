"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.secretKeyOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyOperationError
    target = SecretKeyTarget()
