"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageAccessErrors.failedInspectElementStorage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectElementStorage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectElementStorage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectElementStorage
    target = ElementStorageTarget()