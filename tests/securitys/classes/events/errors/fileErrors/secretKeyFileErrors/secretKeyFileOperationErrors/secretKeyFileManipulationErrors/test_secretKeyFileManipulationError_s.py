"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.secretKeyFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileManipulationError
    target = SecretKeyFileTarget()
