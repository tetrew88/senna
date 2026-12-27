"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedUpdateConfigFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateConfigFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateConfigFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateConfigFileTags
    target = ConfigFileTarget()
