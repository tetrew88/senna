"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedChangeElementStorageState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeElementStorageState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeElementStorageState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeElementStorageState
    target = ElementStorageTarget()