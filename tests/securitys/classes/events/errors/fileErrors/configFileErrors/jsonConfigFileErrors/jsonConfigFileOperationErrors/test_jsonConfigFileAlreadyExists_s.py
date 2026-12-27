"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileAlreadyExists
    target = JsonConfigFileTarget()
