"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedInitializeElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeElementStorage
    target = ElementStorageTarget()