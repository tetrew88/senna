"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.secretKeyAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyAccessDenied
    target = SecretKeyTarget()
