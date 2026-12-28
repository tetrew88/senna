"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileReadOnlyError
    target = SecretKeyFileTarget()
