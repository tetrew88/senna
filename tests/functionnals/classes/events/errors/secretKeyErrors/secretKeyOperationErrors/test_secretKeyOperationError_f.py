"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.secretKeyOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyOperationError
    target = SecretKeyTarget()
