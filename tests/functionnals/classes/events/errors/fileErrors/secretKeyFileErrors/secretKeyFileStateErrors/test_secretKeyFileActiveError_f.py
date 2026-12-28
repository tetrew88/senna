"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileActiveError
    target = SecretKeyFileTarget()
