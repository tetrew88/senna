"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedUpdateElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementStorage
    target = ElementStorageTarget()