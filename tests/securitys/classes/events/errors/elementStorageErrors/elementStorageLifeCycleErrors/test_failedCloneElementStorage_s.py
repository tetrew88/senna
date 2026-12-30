"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedCloneElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneElementStorage
    target = ElementStorageTarget()