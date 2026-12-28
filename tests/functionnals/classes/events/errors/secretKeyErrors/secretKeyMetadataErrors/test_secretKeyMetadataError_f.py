"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyMetadataErrors.secretKeyMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyMetadataError
    target = SecretKeyTarget()
