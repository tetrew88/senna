"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.secretKeyTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyTagsError
    target = SecretKeyTarget()
