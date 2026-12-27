"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.jsonFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileStorageError
    target = JsonFileTarget()
