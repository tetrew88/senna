"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedSaveElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveElementStorage
    target = ElementStorageTarget()