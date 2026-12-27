"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.externalHostStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostStorageError
    target = ExternalHostTarget()
