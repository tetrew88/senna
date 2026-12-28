"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.secretKeyFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileInformationError
    target = SecretKeyFileTarget()
