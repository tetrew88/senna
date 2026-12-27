"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.configFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileWriteError
    target = ConfigFileTarget()
