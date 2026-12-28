"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileStateError
    target = SecretKeyFileTarget()
