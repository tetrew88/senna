"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedChangeFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeFileState
    target = FileTarget()
