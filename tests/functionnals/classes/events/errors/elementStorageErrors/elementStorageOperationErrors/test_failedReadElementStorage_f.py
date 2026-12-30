"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedReadElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedReadElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedReadElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedReadElementStorage
    target = ElementStorageTarget()