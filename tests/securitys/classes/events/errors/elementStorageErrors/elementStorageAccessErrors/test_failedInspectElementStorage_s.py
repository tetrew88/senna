"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.failedInspectElementStorage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectElementStorage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectElementStorage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectElementStorage
    target = ElementStorageTarget()