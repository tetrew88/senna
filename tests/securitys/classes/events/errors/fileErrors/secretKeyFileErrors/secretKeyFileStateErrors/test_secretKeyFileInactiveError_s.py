"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileInactiveError
    target = SecretKeyFileTarget()
