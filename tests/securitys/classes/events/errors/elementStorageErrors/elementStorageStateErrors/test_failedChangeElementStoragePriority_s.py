"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedChangeElementStoragePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeElementStoragePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeElementStoragePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeElementStoragePriority
    target = ElementStorageTarget()