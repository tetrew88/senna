"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.failedDeserializeElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeElementStorage
    target = ElementStorageTarget()