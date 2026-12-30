"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedWriteElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedWriteElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedWriteElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedWriteElementStorage
    target = ElementStorageTarget()