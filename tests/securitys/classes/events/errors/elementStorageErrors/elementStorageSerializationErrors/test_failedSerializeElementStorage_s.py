"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.failedSerializeElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeElementStorage
    target = ElementStorageTarget()