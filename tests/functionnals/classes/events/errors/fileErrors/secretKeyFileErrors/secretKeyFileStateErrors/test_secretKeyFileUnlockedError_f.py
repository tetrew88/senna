"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileUnlockedError
    target = SecretKeyFileTarget()
