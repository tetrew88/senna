"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.secretKeyFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileTagsError
    target = SecretKeyFileTarget()
