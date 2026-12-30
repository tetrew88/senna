"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedReadElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadElementStorage
    target = ElementStorageTarget()