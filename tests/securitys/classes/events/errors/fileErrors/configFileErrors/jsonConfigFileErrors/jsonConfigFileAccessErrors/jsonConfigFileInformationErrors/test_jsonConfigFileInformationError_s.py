"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.jsonConfigFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileInformationError
    target = JsonConfigFileTarget()
