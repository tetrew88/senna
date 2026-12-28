"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.externalProcessStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessStorageError
    target = ExternalProcessTarget()
