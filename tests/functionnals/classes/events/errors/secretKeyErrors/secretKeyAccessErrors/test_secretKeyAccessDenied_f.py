"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.secretKeyAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyAccessDenied
    target = SecretKeyTarget()
