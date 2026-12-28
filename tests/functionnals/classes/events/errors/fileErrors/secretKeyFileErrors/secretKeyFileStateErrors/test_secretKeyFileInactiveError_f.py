"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileInactiveError
    target = SecretKeyFileTarget()
