"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.sennaHostStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostStorageError
    target = SennaHostTarget()
