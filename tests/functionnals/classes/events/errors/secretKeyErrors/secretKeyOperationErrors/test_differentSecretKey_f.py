"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.differentSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_differentSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DifferentSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DifferentSecretKey
    target = SecretKeyTarget()
