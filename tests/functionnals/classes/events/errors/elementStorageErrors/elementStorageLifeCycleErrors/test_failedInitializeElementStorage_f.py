"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedInitializeElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeElementStorage
    target = ElementStorageTarget()