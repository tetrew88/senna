"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedSaveElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveElementStorage
    target = ElementStorageTarget()