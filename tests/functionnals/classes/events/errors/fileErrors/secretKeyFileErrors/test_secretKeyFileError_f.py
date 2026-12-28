"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileError
    target = SecretKeyFileTarget()
