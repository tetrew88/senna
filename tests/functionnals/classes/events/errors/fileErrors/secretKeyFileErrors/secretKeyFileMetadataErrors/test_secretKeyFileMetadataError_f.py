"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileMetadataErrors.secretKeyFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileMetadataError
    target = SecretKeyFileTarget()
