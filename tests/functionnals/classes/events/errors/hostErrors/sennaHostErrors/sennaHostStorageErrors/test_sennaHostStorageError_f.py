"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.sennaHostStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostStorageError
    target = SennaHostTarget()
