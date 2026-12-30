"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedChangeElementStorageState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeElementStorageState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeElementStorageState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeElementStorageState
    target = ElementStorageTarget()