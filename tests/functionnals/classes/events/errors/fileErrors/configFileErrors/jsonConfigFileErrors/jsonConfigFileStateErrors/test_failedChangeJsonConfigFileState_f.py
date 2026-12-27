"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeJsonConfigFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeJsonConfigFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeJsonConfigFileState
    target = JsonConfigFileTarget()
