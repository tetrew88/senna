"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.secretKeyFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileManipulationError
    target = SecretKeyFileTarget()
