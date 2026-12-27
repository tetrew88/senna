"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeJsonFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeJsonFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeJsonFileState
    target = JsonFileTarget()
