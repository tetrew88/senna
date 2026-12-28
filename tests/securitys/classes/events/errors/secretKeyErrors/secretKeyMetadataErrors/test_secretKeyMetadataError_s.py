"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.secretKeyMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyMetadataError
    target = SecretKeyTarget()
