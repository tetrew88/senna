"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageStateErrors.failedChangeElementStoragePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeElementStoragePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeElementStoragePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeElementStoragePriority
    target = ElementStorageTarget()