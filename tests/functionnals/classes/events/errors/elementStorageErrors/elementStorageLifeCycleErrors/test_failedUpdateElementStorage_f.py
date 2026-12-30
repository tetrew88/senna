"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedUpdateElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementStorage
    target = ElementStorageTarget()