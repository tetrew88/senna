"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedCloneElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneElementStorage
    target = ElementStorageTarget()