"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileAccessDenied
    target = SecretKeyFileTarget()
