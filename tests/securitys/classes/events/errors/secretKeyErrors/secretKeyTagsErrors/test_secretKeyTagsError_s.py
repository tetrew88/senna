"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.secretKeyTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyTagsError
    target = SecretKeyTarget()
