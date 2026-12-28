"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.sennaProcessStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStorageError
    target = SennaProcessTarget()
