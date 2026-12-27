"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.jsonFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileStorageError
    target = JsonFileTarget()
