"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStorageErrors.failedLoadElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadElementStorage
    target = ElementStorageTarget()