"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.failedDeserializeElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeElementStorage
    target = ElementStorageTarget()