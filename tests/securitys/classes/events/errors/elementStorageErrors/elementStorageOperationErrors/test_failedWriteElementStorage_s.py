"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedWriteElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteElementStorage
    target = ElementStorageTarget()