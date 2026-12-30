"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedCreateElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateElementStorage
    target = ElementStorageTarget()