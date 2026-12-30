"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedOpenElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedOpenElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedOpenElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedOpenElementStorage
    target = ElementStorageTarget()