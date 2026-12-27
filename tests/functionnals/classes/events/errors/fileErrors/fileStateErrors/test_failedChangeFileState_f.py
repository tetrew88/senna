"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedChangeFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeFileState
    target = FileTarget()
