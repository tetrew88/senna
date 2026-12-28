"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.externalProcessStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessStorageError
    target = ExternalProcessTarget()
