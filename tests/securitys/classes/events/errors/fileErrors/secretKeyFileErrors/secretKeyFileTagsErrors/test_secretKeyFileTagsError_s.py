"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.secretKeyFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileTagsError
    target = SecretKeyFileTarget()
