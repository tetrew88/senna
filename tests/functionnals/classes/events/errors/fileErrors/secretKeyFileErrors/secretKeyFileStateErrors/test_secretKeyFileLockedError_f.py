"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileLockedError
    target = SecretKeyFileTarget()
