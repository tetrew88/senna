"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.elementStorageExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageExpiredError
    target = ElementStorageTarget()