"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.invalidSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSecretKey
    target = SecretKeyTarget()
