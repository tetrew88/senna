"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.secretKeyAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyAccessError
    target = SecretKeyTarget()
