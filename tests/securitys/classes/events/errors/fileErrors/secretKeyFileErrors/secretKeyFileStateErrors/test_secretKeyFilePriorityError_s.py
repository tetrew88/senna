"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFilePriorityError
    target = SecretKeyFileTarget()
