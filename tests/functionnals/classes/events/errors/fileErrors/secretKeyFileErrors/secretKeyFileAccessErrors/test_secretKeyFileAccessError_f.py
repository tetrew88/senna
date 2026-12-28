"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileAccessError
    target = SecretKeyFileTarget()
