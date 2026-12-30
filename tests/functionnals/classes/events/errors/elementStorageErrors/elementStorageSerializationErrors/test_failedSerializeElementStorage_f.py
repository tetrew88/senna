"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.failedSerializeElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeElementStorage
    target = ElementStorageTarget()