"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileAlreadyExists
    target = JsonFileTarget()
