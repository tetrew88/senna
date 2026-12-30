"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedCreateElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateElementStorage
    target = ElementStorageTarget()