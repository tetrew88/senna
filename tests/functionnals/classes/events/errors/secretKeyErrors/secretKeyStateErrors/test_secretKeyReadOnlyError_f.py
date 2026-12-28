"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyReadOnlyError
    target = SecretKeyTarget()
