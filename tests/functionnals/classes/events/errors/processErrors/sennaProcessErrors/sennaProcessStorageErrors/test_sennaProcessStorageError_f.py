"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.sennaProcessStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessStorageError
    target = SennaProcessTarget()
