"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.secretKeyFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileWriteError
    target = SecretKeyFileTarget()
