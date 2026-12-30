"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.failedOpenElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedOpenElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedOpenElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedOpenElementStorage
    target = ElementStorageTarget()